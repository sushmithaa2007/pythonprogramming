
import json
import urllib.request

MODEL = "llama3.2:1b"

tickets = [
    {"id": 1, "message": "I cannot log in to my account.", "label": "Account"},
    {"id": 2, "message": "I was charged twice for my order.", "label": "Billing"},
    {"id": 3, "message": "My package has not arrived yet.", "label": "Shipping"},
    {"id": 4, "message": "The application crashes whenever I open it.", "label": "Technical"},
    {"id": 5, "message": "I want to request a refund for my purchase.", "label": "Billing"}
]

categories = ["Account", "Billing", "Shipping", "Technical"]

json_prompt = """
Classify the customer support ticket into one category:
Account, Billing, Shipping, Technical.

Return only a valid JSON object in this exact format:
{"category": "Billing"}

Do not include explanations or markdown.
"""


def classify_json(message):

    prompt = json_prompt + "\nTicket: " + message

    data = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0
        }
    }

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["response"]


valid_count = 0

print("JSON TEST RESULTS\n")

for ticket in tickets:

    output = classify_json(ticket["message"])

    try:
        parsed = json.loads(output)

        if (
            isinstance(parsed, dict)
            and isinstance(parsed.get("category"), str)
            and parsed["category"] in categories
        ):
            valid_count += 1
            status = "Valid JSON"
        else:
            status = "Invalid JSON structure"

    except (json.JSONDecodeError, TypeError):
        status = "Invalid JSON"

    print("Ticket:", ticket["id"])
    print("Output:", output)
    print("Status:", status)
    print()

print("FINAL JSON SCORE:", valid_count, "/5")

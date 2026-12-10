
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

zero_shot_prompt = """
Classify the customer support ticket into one category:
Account, Billing, Shipping, Technical.

Return only the category name.
"""

few_shot_prompt = """
Classify the customer support ticket into one category:
Account, Billing, Shipping, Technical.

Examples:

Ticket: I forgot my password.
Category: Account

Ticket: My payment was deducted twice.
Category: Billing

Ticket: My parcel is delayed.
Category: Shipping

Ticket: The app crashes when opened.
Category: Technical

Return only the category name.
"""


def classify(message, prompt_template):

    prompt = prompt_template + "\nTicket: " + message + "\nCategory:"

    data = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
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

    answer = result["response"].strip()

    for category in categories:
        if category.lower() in answer.lower():
            return category

    return "Invalid"


zero_score = 0
few_score = 0

print("ZERO-SHOT RESULTS")

for ticket in tickets:
    prediction = classify(ticket["message"], zero_shot_prompt)

    if prediction == ticket["label"]:
        zero_score += 1

    print(
        ticket["id"],
        "Actual:", ticket["label"],
        "| Predicted:", prediction
    )


print("\nFEW-SHOT RESULTS")

for ticket in tickets:
    prediction = classify(ticket["message"], few_shot_prompt)

    if prediction == ticket["label"]:
        few_score += 1

    print(
        ticket["id"],
        "Actual:", ticket["label"],
        "| Predicted:", prediction
    )


print("\nFINAL SCORES")
print("Zero-shot:", zero_score, "/5")
print("Few-shot:", few_score, "/5")

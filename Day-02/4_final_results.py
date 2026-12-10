
print("DAY 2 - SUPPORT TICKET CLASSIFIER")
print("--------------------------------")

print("\n1. ZERO-SHOT PROMPT")
print("""
Classify the customer support ticket into one category:
Account, Billing, Shipping, Technical.

Return only the category name.
""")

print("\n2. FEW-SHOT PROMPT")
print("""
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
""")

print("\n3. ROUTING SCORES")
print("Zero-shot: 1/5")
print("Few-shot: 2/5")

print("\n4. JSON SCORE")
print("Valid JSON responses: 5/5")

print("\n5. LIMITATION")
print("""
The model sometimes predicts the wrong category.
For example, it classified billing and shipping
tickets as Account. Valid JSON does not guarantee
correct classification.
""")

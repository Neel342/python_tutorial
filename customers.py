customers = [
    {"name": "A", "purchases": [50, 200, 300], "active": True},
    {"name": "B", "purchases": [500, 20], "active": False},
    {"name": "C", "purchases": [150, 250], "active": True}
]

total_revenue = 0

for customer in customers:
    if customer["active"]:
        for amount in customer["purchases"]:
            if amount >= 100:
                total_revenue += amount * 1.10   # adding 10% tax

print("Total Revenue:", total_revenue)


products = [
    ("Laptop", "Electronics", 1000),
    ("Shirt", "Clothing", 50),
    ("Phone", "Electronics", 500)
]

total = 0

for product in products:
    name, category, price = product
    
    if category == "Electronics":
        discounted_price = price * 0.80   # 20% discount
        total += discounted_price

print("Total Discounted Price:", total)


students = [
    {"name": "A", "marks": [50, 60, 70]},
    {"name": "B", "marks": [30, 40]},
    {"name": "C", "marks": [80, 90]}
]

total = 0

for student in students:
    marks = student["marks"]
    avg = sum(marks) / len(marks)
    
    if avg >= 60:
        for mark in marks:
            total += mark + 5   # add grace marks

print("Total of Updated Marks:", total)

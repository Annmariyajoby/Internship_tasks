products = [
    {"name": "Laptop", "price": 50000, "quantity": 2},
    {"name": "Mobile", "price": 20000, "quantity": 3},
    {"name": "Tablet", "price": 15000, "quantity": 2}
]

def calculate_revenue(products):

    total_revenue = 0

    for product in products:

        revenue = product["price"] * product["quantity"]

        total_revenue += revenue

        print(product["name"], "Revenue:", revenue)

    return total_revenue


try:

    total = calculate_revenue(products)

    print("--------------------")
    print("Total Sales Revenue:", total)

except (KeyError, TypeError) as error:

    print("Data processing error:", error)

# A04 - Shop Stock Checker

# Task 1: Create the products list

products = [
    {
        "name": "Notebook",
        "category": "Stationery",
        "stock": 3,
        "target": 10
    },
    {
        "name": "Pen",
        "category": "Stationery",
        "stock": 8,
        "target": 8
    },
    {
        "name": "Soap",
        "category": "Household",
        "stock": 0,
        "target": 4
    },
    {
        "name": "Rice",
        "category": "Food",
        "stock": 6,
        "target": 5
    },
    {
        "name": "Tea",
        "category": "Food",
        "stock": 2,
        "target": 6
    }
    ,{ "name": "abread",
            "category": "Food",
            "stock": 1,
            "target": 3}
]


# Task 2: Print the shop stock report

print("SHOP STOCK REPORT")

print("Products:", len(products))

total_stock = 0

for product in products:
    total_stock = total_stock + product["stock"]

print("Units in stock:", total_stock)


# Task 3: Count unique categories

categories = set()

for product in products:
    categories.add(product["category"])

print("Categories:", len(categories))


# Task 4: Create the restock list

restock_count = 0
units_to_order = 0

print("RESTOCK LIST")

for product in products:

    if product["stock"] < product["target"]:

        needed = product["target"] - product["stock"]

        print(product["name"], "order", needed)

        restock_count = restock_count + 1

        units_to_order = units_to_order + needed


print("Products to restock:", restock_count)

print("Units to order:", units_to_order)


# Task 5: Testing evidence

# Check B:
# Changed Pen stock from 8 to 7.
# Expected: Pen order 1.
# Expected products to restock: 4.
# Expected units to order: 16.
# Restore Pen stock to 8 after testing.

# Check D:
# Added Bread with category Food, stock 1, target 3.
# Expected products: 6.
# Expected units in stock: 20.
# Expected categories: 3.
# Expected products to restock: 4.
# Expected units to order: 17.
# Remove Bread after testing.
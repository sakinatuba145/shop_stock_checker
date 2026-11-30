products = [{"name": "Milk", "category": "Food", "stock": 15, "target": 20},
            {"name": "Sugar", "category": "Food", "stock": 5, "target": 7},
            {"name": "Shampoo", "category": "Household", "stock": 25, "target": 5},
            {"name": "Pencil", "category": "Stationery", "stock": 40, "target": 15},
            {"name": "Bread", "category": "Food", "stock": 8, "target": 6},
            {"name": "Notebook", "category": "Stationery", "stock": 10, "target": 10},
            {"name": "Pen", "category": "Stationery", "stock": 12, "target": 22},
            {"name": "Soap", "category": "Household", "stock": 5, "target": 30},
            {"name": "Rice", "category": "Food", "stock": 100, "target": 50},
            {"name": "Window", "category": "Household", "stock": 10, "target": 6},]

print("Products: ", len(products))

total_stock = 0
for product in products:
    total_stock += product["stock"]

print("Unit in stock: ", total_stock)

categories = set()
for product in products:
    categories.add(product["category"])
print("Category: ", len(categories))

products_to_restock = 0
units_to_order = 0

for product in products:
    if product["stock"] < int(product["target"]):
        needed = product["target"] - int(product["stock"])
        print(product["name"], "order" , needed)
        products_to_restock += 1
        units_to_order += needed

print("Products to restock: ", products_to_restock)
print("Unit to order: ", units_to_order)


# max_stock = 0
# for product in products:
#     if product["stock"] > int(max_stock):
#         max_stock = product["stock"]
#
#         print("You don't have to prepare these stocks: ", max_stock, product["name"])

max_stock = 0
max_product = ""

for product in products:
    if product["stock"] > int(max_stock):
        max_stock = product["stock"]
        max_product = product["name"]

print("The product with the highest stock is:", max_product)
print("Maximum stock:", max_stock)

minimum_stock = products[0]["stock"]
minimum_product = products[0]["name"]

for product in products:
    if product["stock"] < int(minimum_stock):
        minimum_stock = product["stock"]
        minimum_product = product["name"]

print("The product with the lowest stock is:", minimum_product)
print("Minimum stock:", minimum_stock)
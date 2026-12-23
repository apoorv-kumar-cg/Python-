# # Q-1
# student={
#     "name":"Apoorv",
#     "roll.no":20,
#     "cource":"B.tech",
#     "city":"gaya"
# }

# print(student.keys())
# print(student.values())

# [===========================================================]
# Q-2

# capitals = {
#     "India": "New Delhi",
#     "Japan": "Tokyo",
#     "France": "Paris",
#     "Brazil": "Brasília",
#     "Australia": "Canberra"
# }

# for key,value in capitals.items():
#     print(f"country:-{key} and the capital:-{value}")

# [===========================================================]
# Q-3

# book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
# print(book.get("title","Not Available"))
# print(book.get("author","Not Available"))
# print(book.get("price","Not Available"))
# print(book.get("publisher", "Not Available"))

# [===========================================================]

# Q-4

# shopping_cart = {
#     "Apples": 6,
#     "Milk (1L)": 2,
#     "Whole Wheat Bread": 1,
#     "Eggs (pack of 6)": 2,
# }

# print(shopping_cart.clear())
# print(shopping_cart)

# [===========================================================]

# # Q-5
# marks = {
#     "Mathematics": 92,
#     "Physics": 85,
#     "Chemistry": 88,
#     "Computer Science": 95,
#     "English": 90,
# }

# a=marks.values()
# print(a)

# [===========================================================]

# # Q-6
# products = {
#     "Laptop": 55000,
#     "Mouse": 650,
#     "Keyboard": 1200,
#     "Monitor": 14500
# }

# name = input("Enter product name: ")
# price = products.get(name, "Product not found")
# print(price)

# [===========================================================]

# # Q-7
# fruits = {"Apple": 120, "Banana": 50, "Mango": 90}

# name = input("Enter fruit name: ")
# if name in fruits.keys():
#     print(f"{name} is available.")
# else:
#     print(f"{name} is not available.")

# price = int(input("Enter price: "))
# if price in fruits.values():
#     print(f"A fruit  {price} exists.")
# else:
#     print(f"No fruit {price} found.")

# [===========================================================]

# # Q-8
# employees = {
#     "Aarav": 45000,
#     "Neha": 38000,
#     "Rohan": 52000,
#     "Priya": 40000,
#     "Vikram": 60000,
# }

# count = 0
# for name, salary in employees.items():
#     if salary > 40000:
#         print(f"{name}: {salary}")
#         count += 1

# print("Employees earning more than 40000:", count)

# [===========================================================]

# # Q-9
# numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}

# even = []
# odd = []
# for key, value in numbers.items():
#     if value % 2 == 0:
#         even.append(key)
#     else:
#         odd.append(key)

# print("Keys with even values:", even)
# print("Keys with odd values:", odd)

# [===========================================================]

# # Q-10
# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}

# total_revenue = 0
# for item in price:
#     revenue = price[item] * quantity.get(item, 0)
#     print(f"{item} revenue: {revenue}")
#     total_revenue += revenue

# print("Total revenue:", total_revenue)

# [===========================================================]

# # Q-11
# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98},
# }

# for name, subjects in students.items():
#     print(f"Student: {name}")

#     for subject, mark in subjects.items():
#         print(f"  {subject}: {mark}")


#     total = sum(subjects.values())
#     percentage = total / len(subjects)
#     print(f"Total: {total}")
#     print(f"Percentage: {percentage}%")

# [===========================================================]

# # Q-12
# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98},
# }

# topper = ""

# highest_total = 0
# for name, subjects in students.items():
#     total = sum(subjects.values())
#     if total > highest_total:
#         highest_total = total
#         topper = name



# print(f"Class Topper: {topper} with {highest_total} marks")

# [===========================================================]

# # Q-13
# stock = {
#     "Pen": 25,
#     "Notebook": 6,
#     "Eraser": 4,
#     "Marker": 15,
#     "Stapler": 8,
# }

# print("Products with stock below 10:")

# for product, qty in stock.items():
#     if qty < 10:
#         print(f"{product}:{qty}")

# total_stock = sum(stock.values())
# print("Total stock:", total_stock)

# [===========================================================]


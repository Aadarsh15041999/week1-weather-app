#----------B1. Student Report Processor

# students = [
#    {"name": "Aadarsh", "marks": 82, "subject": "Python"},
#    {"name": "Riya", "marks": 55, "subject": "Python"},
#    {"name": "Karan", "marks": 91, "subject": "Math"},
#    {"name": "Neha", "marks": 38, "subject": "Math"},
# ]

#Part 1: Build a dict comprehension: name -> "Pass"/"Fail" (pass = marks ≥ 40)
# studentsDict = {entry["name"]: "Pass" if entry["marks"] >= 40 else "Fail" for entry in students }
# print(studentsDict)

"""Part 2: Using a for loop with enumerate(start=1), 
print each failing student like: "Alert 1: Neha failed Math with 38 marks"
"""
# alert_num = 1
# for entry in students:
#    if entry["marks"] < 40:
#        print(f"Alert {alert_num}: {entry['name']} failed {entry['subject']} with {entry['marks']} marks")
#        alert_num += 1

#Part 3: Wrap access to students[10] (out-of-range index) in try/except to catch an IndexError gracefully (new exception type — look up what it means if unfamiliar)
# try:
#    stud10 = students[10]
# except IndexError:
#    print("Index out of range")


#----------B2. Inventory Alert System

# inventory = [
#     {"item": "Laptop", "stock": 4, "reorder_level": 5},
#     {"item": "Mouse", "stock": 25, "reorder_level": 10},
#     {"item": "Keyboard", "stock": 2, "reorder_level": 5},
#     {"item": "Monitor", "stock": 15, "reorder_level": 8},
# ]

# Part 1: List comprehension: item names where stock < reorder_level (needs restocking)
# inventoryList = [entry['item'] for entry in inventory if entry['stock'] < entry['reorder_level']]
# print(inventoryList)

"""Part 2: Dict comprehension: item -> stock for only items that need restocking 
(combine filtering + dict comprehension in one line)"""

# inventoryDict = {entry['item']: entry["stock"] for entry in inventory if entry['stock'] < entry['reorder_level']}
# print(inventoryDict)

#Part 3: Loop with enumerate printing a numbered restock order list for those items only
# for index, (item, stock) in enumerate(inventoryDict.items(), start=1):
#     print(f"Restock {index}: {item} (current stock: {stock})")


#----------B2. Safe Data Merger

api_response_1 = {"city": "Mumbai", "temp_c": 34}
api_response_2 = {"city": "Mumbai"}  # humidity missing on purpose

# Part 1: Try to build a merged dict {"city": ..., "temp_c": ..., "humidity": ...} 
# from both sources
#Part 2: If humidity isn't found in either dict, catch it and default to "N/A" instead of crashing

#city = api_response_1["city"]
#temp = api_response_1["temp_c"]

# try:
#     humidity = api_response_1["humidity"]
# except KeyError:
#     humidity = "N/A"

# merged = {"city": city, "temp_c": temp, "humidity": humidity}
# print(merged)

#Part 3 (stretch): Do this using .get() instead of try/except and compare — which is cleaner here and why?
city = api_response_1.get("city", "N/A")
temp = api_response_1.get("temp_c", "N/A")
humidity = api_response_1.get("humidity", "N/A")

merged2 = {"city": city, "temp_c": temp, "humidity": humidity}
print(merged2)
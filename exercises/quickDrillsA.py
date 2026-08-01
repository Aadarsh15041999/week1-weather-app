"""A1. Given prices = [250, 899, 45, 1200, 60], 
write a list comprehension to get only prices above 100.
"""
#prices = [250, 899, 45, 1200, 60]
#prices_above_100 = [ n for n in prices if n > 100]
#print(prices_above_100)


"""A2. Given users = {"Aadarsh": 26, "Rahul": 30, "Priya": 22}, 
write a dict comprehension that keeps only people aged 25+.
"""
#users = {"Aadarsh": 26, "Rahul": 30, "Priya": 22}
#usersPlus25 = {key : value for key, value in users.items() if value > 25}
#print(usersPlus25)

"""A3. Write a for loop using enumerate(start=1) 
that prints "Item 1: <value>" for items = ["Pen", "Notebook", "Bag"].
"""
#items = ["Pen", "Notebook", "Bag"]
#for index, value in enumerate(items, start = 1):
#    print(f"Item {index}: {value}")

"""A4. Given data = {"name": "Aadarsh", "role": "IT Support"}, 
safely try to access data["salary"] using try/except KeyError, 
printing "salary info not available" if missing.

"""
#data = {"name": "Aadarsh", "role": "IT Support"}
#try:
#    salary = data["salary"]
#    print("Salary is present in data dictionary.")
#except KeyError:
#    print("salary info not available")

"""A5. Write a list comprehension that converts words = ["python", "git", "linux"] 
into their uppercase versions.
"""
#words = ["python", "git", "linux"]
#wordsUpper = [strr.upper() for strr in words]
#print(wordsUpper)

"""A6. Given scores = [45, 78, 92, 33, 88], write a dict comprehension mapping 
each score to "Pass" if ≥40 else "Fail". 
(Hint: you'll need a conditional inside the value expression — 
different from filtering with if at the end.)
"""
scores = [45, 78, 92, 33, 88]
scoresDict = {i: ("Pass" if i >= 40 else "Fail") for i in scores}
print(scoresDict)
inventory = {"notebook": 4, "pen": 12}
item = "pen"
quantity = inventory.get(item, 0)
print(f"{item}: {quantity}")

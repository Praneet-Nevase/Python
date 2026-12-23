Items = ["Pencil", "Eraser", "Sharpener", "Pouch", "Bag"]
Stock = [12, 0, 4, 9, 6]

Inventory = {i: c for i,c in zip(Items, Stock)}
print("Full inventory", Inventory)

in_stock = [i for i in Items if Inventory[i]>0]
print("Items in stock",in_stock)

chosen_items = input("What do you want to buy")

if chosen_items not in Inventory or Inventory[chosen_items] == 0:
    print("Out of stock")
    exit()

print("LOL")

price = [10, 5, 5, 45, 95]

price1 = list(map(lambda x:x + 5, price))
print("Price list", price1)

items_index = Items.index(chosen_items)
chosen_price = price1[items_index]
print(f"Price of {chosen_items} is {chosen_price}")
#Cafe Mangement System:

menu={
    'pizza':40,
    'pasta':50,
    'Burger':60,
    'salad':70,
    'coffe':80,
    }
#greet
print("Welcome to python restaurant")
print("pizza:rs 40\n,pasta: rs 50\n,burger: rs 60\n,salad:rs 70\n,coffe:rs 80")
order_total=0
item1=input("Enter the name of the item you want to order:")
if item1 in menu:
    order_total += menu[item1]
    print(f"your item {item1} has been added to your order")
else:
    print(f"Ordered item {item1} is not avalible yet!")
another_order=input("Do you want to add another item? (yes/no)")
if another_order == "yes":
    item2=input("Enter the name or secound item=")
    if item2 in menu:
        order_total += menu[item2]
        print(f"item {item2} has been added to order")
    else:
        print(f"orderd item {item2}is not avaialable")
print(f"The total_amount of item to pay {order_total}")
        
        




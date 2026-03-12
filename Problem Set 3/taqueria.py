menu_dict = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

total_cost = 0
while True:
    try:
        item = input("Item: ")
        total_cost += menu_dict[item.title()]
        print(f"Total: ${float(total_cost)}")
        
    # in windows 'ctrl + z' to call EOF
    except EOFError:
        break
    except KeyError:
        pass
        
    
print(f"Final Cost: ${float(total_cost)}")
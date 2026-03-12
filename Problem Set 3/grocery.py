grocery_dict = {}


while True:
    try:
        item = input("").lower()
        if item not in grocery_dict:
            grocery_dict[item] = 1
        else:
            grocery_dict[item] += 1
            
    # in windows 'ctrl + z' to call EOF        
    except EOFError:
        break
    except KeyError:
        pass
    
# sorting "grocery_dict"
sorted_dict = dict(sorted(grocery_dict.items()))  
for item in sorted_dict:
    print(f"{sorted_dict[item]} {item.upper()}")
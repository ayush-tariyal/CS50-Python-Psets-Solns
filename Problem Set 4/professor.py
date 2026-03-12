from random import randint


def main():
    while True:
        try:
            level = get_level()
            break
        except ValueError:
            pass
    
    int_list = [] 
       
    if 4 > level > 0:
        for _ in range(10):
            (x, y) = generate_integer(level)
            int_list.append((x, y))
    else:
        print("Level out of range")
        main()
        
        
    total_marks = 0    
    for tup in int_list:
        ans = input(f"{tup[0]} + {tup[1]} = ")
        if int(ans) == tup[0] + tup[1]:
            total_marks += 1
        else:
            i = 3
            while i > 0:
                print("EEE")
                i -= 1
                ans = input(f"{tup[0]} + {tup[1]} = ")
                if int(ans) == tup[0] + tup[1]:
                    break
                else:
                    pass
                
            if i == 0:
                print(f"{tup[0]} + {tup[1]} = {tup[0] + tup[1]}")
                
                
    print(f"Total Marks: {total_marks} out of 10")
            


def get_level():
    return int(input("Level: "))


def generate_integer(level):
    
    if level == 1:
        x = randint(0, 9)
        y = randint(0, 9)
    elif level == 2:
        x = randint(10, 99)
        y = randint(10, 99)
    else:
        x = randint(100, 999)
        y = randint(100, 999)
        
    return [x, y]


if __name__ == "__main__":
    main()
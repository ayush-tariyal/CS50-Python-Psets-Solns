def main():
    frac_value = ask_user()
    if frac_value > 1:
        main()
    elif 0 <= frac_value <= 0.01:
        print("E")
    elif 0.99 <=frac_value <= 1:
        print("F")
    else:
        print(f"{int(frac_value * 100)}%")
    
def ask_user():
    while True:
        user_input = input("Fraction: ")
        x, y = user_input.split("/")
        
        try:
            if x.isalnum() == True:
                return float(x) / float(y)
        except (ValueError, ZeroDivisionError):
            pass


main()
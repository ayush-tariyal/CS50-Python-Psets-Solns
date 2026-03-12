def main():
    user_input = convert(input("Fraction: "))
    print(gauge(user_input))


def convert(fraction):
    x, y = fraction.split("/")
    percentage = float(x) / float(y)
    
    return percentage * 100


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{int(percentage)}%"


if __name__ == "__main__":
    main()
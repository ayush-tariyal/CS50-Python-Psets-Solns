def main():
    prompt = input("What time is it? ")
    time = prompt.split(":")
    meal_time = convert(time)
    
    if 7.00<=meal_time<= 8.00:
        print('breakfast time')
    elif 12.00<=meal_time<= 13.00:
        print('lunch time')
    elif 18.00<=meal_time<= 19.00:
        print('dinner time')
    
    

def convert(time):
    hours = float(time[0])
    mins = float(time[1]) / 60
    return (hours + mins)


if __name__ == "__main__":
    main()
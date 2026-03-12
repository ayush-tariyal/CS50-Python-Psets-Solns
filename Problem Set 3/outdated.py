month_list = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def main():
    
    user_input = ask_user()
    
    while True:
        if " " in user_input:
            month, day, year = user_input.split(" ")
            day = day.split(",")
            if month in month_list:
                if check_day(int(day[0])):
                    print(f"{int(year):02}-{int(month_list.index(month) + 1):02}    -{int(day[0]):02}")
                    break
                else:
                    main()
            else:
                main()
        
        else:
            month, day, year = user_input.split("/")
            if check_month(int(month)):
                print(f"{int(year):02}-{int(month):02}-{int(day):02}")
                break
            else:
                main()
                
        break


def ask_user():
    user_input = input("Date: ")
    return user_input

def check_day(day):
    if 1 <= day <= 31:
        return True
    
def check_month(month):
    if 1 <= month <= 12:
        return True


main()

from datetime import date
import sys
import inflect
import calendar


def main():
    p = inflect.engine()
    
    if len(sys.argv) == 2:
        try:
            year, month, day = sys.argv[1].split("-")
            # print(year, month, day)
            if int(year) <= date.today().year and int(month) <= 12 and int(day) <= 31:
                if calendar.isleap(int(year)):
                    
                    if int(month) == 2 and int(day) <= 29:
                        total_mins = age_in_min(int(year), int(month), int(day))
                        print(f"{p.number_to_words(total_mins).capitalize()} minutes")
                    elif int(month) != 2:
                        total_mins = age_in_min(int(year), int(month), int(day))
                        print(f"{p.number_to_words(total_mins).capitalize()} minutes")
                    else:
                        sys.exit("Since it's a leap year, Feb has 29 days")
                        
                else:        
                    total_mins = age_in_min(int(year), int(month), int(day))
                    print(f"{p.number_to_words(total_mins).capitalize()} minutes")
            else:
                sys.exit("Invalid date")
        except ValueError:
            sys.exit("Invalid date")
    else:
        sys.exit("Invalid data")


def age_in_min(year, month, day) -> int:
    tday = date.today()
    bday = date(year, month, day)
    age_in_days = tday - bday
    return (age_in_days.days * 60 * 24)
    
        

if __name__ == "__main__":
    main()
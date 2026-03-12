import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    # expects a 'str' in any of the 12-hour formats
    # 9:00 AM to 5:00 PM, 9 AM to 5 PM
    if matches := re.search(r"^(.+)to(.+)$", s):
        
        # print(matches.group(1))
        # print(matches.group(2))
        # print(changing_format(matches.group(1)))
        # print(changing_format(matches.group(2)))
    
        return f"{changing_format(matches.group(1))} to {changing_format(matches.group(2))}"
    else:
        raise ValueError("Invalid input value")


def changing_format(time_str):
    time, meridiem = time_str.strip().split(" ")
    # print(time, meridiem)
    
    if meridiem == "PM":
        if ":" in time:
            hrs, mins = time.split(":")
            if int(mins) < 60:
                if hrs == "12":
                    hrs = f"{hrs}"
                else:
                    hrs = f"{int(hrs) +  12}"
                return f"{hrs}:{mins}"
            else:
                raise ValueError("Invalid input value")
        else:
            if int(time) == 12:
                return f"{time}:00"
            else:
                return f"{int(time) + 12}:00"
            
    else:
        if ":" in time:
            hrs, mins = time.split(":")
            if int(mins) < 60:
                if hrs == "12":
                    hrs = "00"
                else:
                    hrs = hrs
                return f"{hrs}:{mins}"
            else:
                raise ValueError("Invalid input value")
        else:
            if int(time) == 12:
                return f"00:00"
            else:
                return f"{time}:00"



if __name__ == "__main__":
    main()
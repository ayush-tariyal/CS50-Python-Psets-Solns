import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    if matches := re.search(r"^(\d+)\.(\d+)\.(\d+)\.(\d+)$", ip):
        match_list = [matches.group(1), matches.group(2), matches.group(3), matches.group(4)]
        if check_less_than_255(match_list) and check_leading_zeroes(match_list):
            return True
        else:
            return False
    else:
        return False

def check_less_than_255(match_list):
    try:
        result = all(int(element) <= 255 for element in match_list)
        return result
    except ValueError:
        return False
    
def check_leading_zeroes(match_list):
    result = all(not item.startswith("00") for item in match_list)
    return result


if __name__ == "__main__":
    main()
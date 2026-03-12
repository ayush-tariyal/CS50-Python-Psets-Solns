import re
import sys


def main():
    print(count(input("Text: ").lower()))


def count(s):
    if matches := re.findall(r"\bum\W", s):
        # print(matches)
        return len(matches)
    else:
        return "No 'um' in the string"


if __name__ == "__main__":
    main()
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    # print(s)
    # print(type(s))
    if matches := re.search(r'^(?:.+)?https?://(?:www\.)?youtube\.com/embed/([a-zA-z0-9]+)(?:.+)?$', s):
        return f"https://youtu.be/{matches.group(1)}"
    return None


if __name__ == "__main__":
    main()
import sys

# print(sys.argv)
# print(len(sys.argv))

if len(sys.argv) <= 1:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) >= 3:
    sys.exit("Too many command-line arguments")    
else:
    if sys.argv[1].endswith(".py"):
        try:
            with open(f"C:\\Users\\jhonn\\OneDrive\\Desktop\\Python CS50\\Problem Set 6\\" + sys.argv[1]) as file:
                lines = file.readlines()
        except FileNotFoundError:
            sys.exit("File does not exist")
        else:
            print(f"Total lines: {len(lines)}")
            # print(lines)
            # print(len(lines))
            line_lstrip = [line.lstrip() for line in lines]
            total_lines = [l for l in line_lstrip if l.startswith('# ') == False]
            # print(total_lines)
            print(f"Total lines without '# ': {len(total_lines)}")
            final_lines = [l for l in total_lines if l != ""]
            print(f"Total lines without '# ' and 'whitespace': {len(final_lines)}")
            # print(final_lines)
    else:
        sys.exit("Not a Python file")
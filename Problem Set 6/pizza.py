import sys
from tabulate import tabulate
import csv

# print(sys.argv)
# print(len(sys.argv))

if len(sys.argv) <= 1:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) >= 3:
    sys.exit("Too many command-line arguments")    
else:
    if sys.argv[1].endswith(".csv"):
        try:
            table_list = []
            with open(f"C:\\Users\\jhonn\\OneDrive\\Desktop\\Python CS50\\Problem Set 6\\" + sys.argv[1]) as file:
                reader = csv.reader(file)
                for row in reader:
                    table_list.append([row[0], row[1], row[2]])
                
            # print(table_list)
            headers = table_list[0]
            # print(headers)
            print(tabulate(table_list[1:], headers=headers, tablefmt="grid"))
                
        except FileNotFoundError:
            sys.exit("File does not exist")
    else:
        sys.exit("Not a CSV file")
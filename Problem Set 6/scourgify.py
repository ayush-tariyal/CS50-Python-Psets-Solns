import sys
import csv

# print(sys.argv)
# print(len(sys.argv))

if len(sys.argv) <= 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) >= 4:
    sys.exit("Too many command-line arguments")    
else:
    if sys.argv[1].endswith(".csv"):
        try:
            before_list = []
            with open(f"C:\\Users\\jhonn\\OneDrive\\Desktop\\Python CS50\\Problem Set 6\\" + sys.argv[1]) as file:
                reader = csv.reader(file)
                for row in reader:
                    before_list.append([row[0], row[1]])
                    
        except FileNotFoundError:
            sys.exit(f"Could not read {sys.argv[1]}")
            
        else:
            # print(before_list)
            names_list = [x for x in before_list[1:]]
            print(names_list)
            
            dict_list = []
            
            for item in names_list:
                last_name, first_name = item[0].split(", ")
                dict_list.append({"first" : first_name,
                                 "last" : last_name,
                                 "house" : item[1]})
                
            # print(dict_list)
            with open(f"C:\\Users\\jhonn\\OneDrive\\Desktop\\Python CS50\\Problem Set 6\\" + sys.argv[2], "w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
                writer.writeheader()
                for item in dict_list:
                    writer.writerow(item)
            
    else:
        sys.exit("Not a CSV file")
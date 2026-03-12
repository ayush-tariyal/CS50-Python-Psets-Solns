def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    
    def start_with_two_letters(s):
        return s[0:2].isalpha()

    def check_len(s):
        if 2<= len(s) <= 6:
            return True
        else:
            return False
    
    def check_last_num(s):
        return s[len(s) - 1].isnumeric()
    
    def check_num_start_0(s):
        num_list = []
        for word in s:
            if word.isnumeric():
                num_list.append(word)
                
        if int(num_list[0]) != 0:
            return True
    
    if s.isalpha():
        if start_with_two_letters(s) and check_len(s):
            return True
    
    elif s.isalnum(): 
        if start_with_two_letters(s) and check_len(s) and check_last_num(s) and check_num_start_0(s):
            return True


if __name__ == "__main__":
    main()
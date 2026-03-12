def main():
    inp = input("Input: ")
    print(f"Output: {shorten(inp)}")


def shorten(word):
    vowel_list = ['a','e','i','o','u']
    new_word_list = [x for x in word if x.lower() not in vowel_list]
    
    return "".join(new_word_list)
    

if __name__ == "__main__":
    main()
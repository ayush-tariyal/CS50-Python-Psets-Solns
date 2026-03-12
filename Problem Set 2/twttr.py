def main():
    inp = input("Input: ")
    print(f"Output: {check_vowel(inp)}")

def check_vowel(word):
    vowel_list = ['a','e','i','o','u']
    new_word_list = [x for x in word if x.lower() not in vowel_list]
    
    return "".join(new_word_list)
    
main()
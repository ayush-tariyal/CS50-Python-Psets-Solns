cam_case = input("camelCase: ")

if cam_case.islower():
    print(f"snake_case: {cam_case}")
else:
    word_index = []
    for letter in cam_case:
        if letter.isupper():
            word_index.append(cam_case.index(letter))
    # print(word_index)
    
    cam_case = cam_case.lower()        
    word_list = [x for x in cam_case]
    
    i = 0
    for index in word_index:
        word_list.insert(index + i, "_")
        i += 1
        
    print("".join(word_list))
        
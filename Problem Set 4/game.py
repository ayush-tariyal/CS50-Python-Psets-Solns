from random import randint

while True:
    try:
        level = int(input("Level: "))
        rand_num = randint(1, level)
        break
    except ValueError:
        pass
    
while True:
    guessed_num = int(input("Guess: "))
    if guessed_num == rand_num:
        print("Just right!")
        break
    elif guessed_num > rand_num:
        print("Too large!")
    else:
        print("Too small")
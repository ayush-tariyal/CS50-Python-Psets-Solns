def main():
    faces = input("")
    print(convert(faces))


def convert(phrase):
    phrase = phrase.replace(":)", "🙂").replace(":(", "🙁")
    return phrase


main()

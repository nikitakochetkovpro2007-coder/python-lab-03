if __name__ == "__main__":
    sentence = input("Введите предложение: ")

    found_letters = []
    for char in sentence:
        if char == "и":
            found_letters.append(char)

    if not found_letters:
        print("Не найдено")
    else:
        print("".join(found_letters))

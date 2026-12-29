if __name__ == "__main__":
    sentence = input("Введите предложение: ")

    result_chars = []
    for position, char in enumerate(sentence, start=1):
        if position % 2 == 1 and char == "о":
            continue
        result_chars.append(char)

    result = "".join(result_chars)
    if result == "":
        print(f"Результат: {repr(result)}")
    else:
        print(f"Результат: {result}")

if __name__ == "__main__":
    sentence = input("Введите предложение: ")

    comma_index = sentence.find(",")
    if comma_index != -1:
        prefix = sentence[:comma_index]
    else:
        prefix = sentence

    count_n = prefix.count("н")
    print(f"Количество букв 'н': {count_n}")

def word_length():
    try:
        sentence = input("Enter a sentence: ")

        words = sentence.split()

        word_dict = {}

        for word in words:
            word_dict[word] = len(word)

        print("Word Length Dictionary:", word_dict)

    except Exception:
        print("Something went wrong")

word_length()
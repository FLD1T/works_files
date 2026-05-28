def read_words(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read().splitlines()


def write_words(filename, words):
    with open(filename, "w", encoding="utf-8") as file:
        for word in words:
            file.write(word + "\n")

def main():
    words = read_words("resources/words.txt")

    alphabetical = sorted(words)
    sort_by_length = sorted(words, key=len)
    reverse_alphabetical = sorted(words, reverse=True)

    write_words("resources/sorted_alphabetically.txt", alphabetical)
    write_words("resources/sorted_by_length.txt", sort_by_length)
    write_words("resources/sorted_reverse.txt", reverse_alphabetical)

main()
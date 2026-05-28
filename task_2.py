search_word = input("Введите слово для поиска: ")

with open("resources/text.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

found_lines = []
count = 0

for i, line in enumerate(lines, start=1):
    words = line.split()

    occurrences = words.count(search_word)

    if occurrences > 0:
        count += occurrences
        found_lines.append(i)
    else:
        pass

with open("resources/search_results.txt", "w", encoding="utf-8") as file:
    if count > 0:
        file.write("Слово найдено\n")
        file.write(f"Количество повторений: {count}\n")
        file.write(f"Номера строк: {found_lines}\n")
    else:
        file.write("Слово не найдено\n")
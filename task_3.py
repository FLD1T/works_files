def read_file(filename):
    with open(f"resources/{filename}", 'r', encoding="utf-8") as file:
        return file.read()

def write_to_file(filename):
    with open("resources/combined.txt", 'a', encoding="utf-8") as file:
        file.write(f"=== Содержимое {filename} ===\n")
        file.write(f"{read_file(filename)}\n")


def main():
    i = 1
    while i <= 3:
        write_to_file(f"file{i}.txt")
        i += 1

main()
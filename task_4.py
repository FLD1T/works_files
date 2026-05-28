def read_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()

def write_file(filename, text):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(text)

def encrypt(text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""

    for letter in text.lower():
        if letter in alphabet:
            index = alphabet.index(letter)
            new_index = (index + 3) % len(alphabet)
            result += alphabet[new_index]
        else:
            result += letter

    return result

def decrypt(text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""

    for letter in text.lower():
        if letter in alphabet:
            index = alphabet.index(letter)
            new_index = (index - 3) % len(alphabet)
            result += alphabet[new_index]
        else:
            result += letter

    return result

def main():
    secret_text = read_file("resources/secret.txt")

    encrypted_text = encrypt(secret_text)
    write_file("resources/encrypted.txt", encrypted_text)

    decrypted_text = decrypt(encrypted_text)
    write_file("resources/decrypted.txt", decrypted_text)
main()
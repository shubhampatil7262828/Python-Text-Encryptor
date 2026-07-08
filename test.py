import random

alphabet_list = [
    'a', 'b', 'c', 'd', 'e',
    'f', 'g', 'h', 'i', 'j',
    'k', 'l', 'm', 'n', 'o',
    'p', 'q', 'r', 's', 't',
    'u', 'v', 'w', 'x', 'y',
    'z'
]

def genrate_key():

    key = {}
    used_number = set()

    for letter in alphabet_list:
        numbers = random.randint(1, 10000)

        while numbers in used_number:
            numbers = random.randint(1, 10000)

        key[letter] = numbers
        used_number.add(numbers)

    decrypt_key = {}

    for letter in key:
        decrypt_key[key[letter]] = letter  # key letter

    return key, decrypt_key


def encrypt(message, key):  # what the message and key is needed to encrypt
    encrypted = []  # empty list is created for storing encrypted message

    for letter in message:  # goes through message one by one finds for the letter in dictionary
        if letter in key:  # if the letter is in dictionary it will give a print in string eg h = 5468 that will be -> "5468"
            encrypted.append(str(key[letter]))
        else:
            encrypted.append(letter)  # this handles the spaces

    return "|".join(encrypted)  # this joins the encrypted key


def decrypt(encrypted_message, decrypt_key):
    decrypted = []

    parts = encrypted_message.split("|")

    for numbers in parts:

        if numbers == " ":
            decrypted.append(" ")
        else:
            numbers = int(numbers)
            decrypted.append(decrypt_key[numbers])

    return "".join(decrypted)


key, decrypt_key = genrate_key()

message = input("Enter message: ").lower()

encrypted = encrypt(message, key)
print("Encrypted:", encrypted)

decrypted = decrypt(encrypted, decrypt_key)
print("Decrypted:", decrypted)
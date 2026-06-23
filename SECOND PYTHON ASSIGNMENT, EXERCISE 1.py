def encrypt_name(full_name, key):
    encrypted = ""

    for char in full_name:

        if char.isupper():
            shifted = chr((ord(char) - ord('A') + key) % 26 + ord('A'))
            encrypted += shifted

        elif char.islower():
            shifted = chr((ord(char) - ord('a') + key) % 26 + ord('a'))
            encrypted += shifted

        else:
            encrypted += char

    if key % 2 == 0:
        encrypted = encrypted[::-1]

    return encrypted


def decrypt_name(encrypted_text, key):

    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]

    decrypted = ""

    for char in encrypted_text:

        if char.isupper():
            shifted = chr((ord(char) - ord('A') - key) % 26 + ord('A'))
            decrypted += shifted

        elif char.islower():
            shifted = chr((ord(char) - ord('a') - key) % 26 + ord('a'))
            decrypted += shifted

        else:
            decrypted += char

    return decrypted


# Main Program
full_name = "Vivian Ngozi"
first_name = full_name.split()[0]
key = len(first_name)

encrypted = encrypt_name(full_name, key)
decrypted = decrypt_name(encrypted, key)

print("Original Name :", full_name)
print("Key           :", key)
print("Encrypted     :", encrypted)
print("Decrypted     :", decrypted)
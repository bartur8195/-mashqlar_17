def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')

            new_char = chr(
                (ord(char) - start + shift) % 26 + start
            )

            result += new_char
        else:
            result += char

    return result

text = input("Matn: ")
shift = int(input("Siljitish: "))

encrypted = encrypt(text, shift)

print("Shifrlangan matn:")
print(encrypted)

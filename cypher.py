def encrypt_text(inputstring, shift):
    ans = ""

    for i in range(len(inputstring)):
        ch = inputstring[i]

        if ch.isupper() and ch.isalpha():
            ans += chr((ord(ch) + shift - 65) % 26 + 65)

        elif ch.isalpha():
            ans += chr((ord(ch) + shift - 97) % 26 + 97)
        elif ch.isdigit():
            ans += chr((ord(ch) + shift - 48) % 26 + 48)
        else:
            ans += chr((ord(ch) + shift - 32) % 26 + 32)
    return ans


def decrypt_text(inputstring, shift):
    return encrypt_text(inputstring, 26 - shift)


a = 'y'

while a == 'y':

    plaintext = str(input("Enter the text: "))
    n = int(input("Enter the number of shift: "))
    crypt = int(input("Encrypt or Decrypt(0 or 1): "))
    if crypt == 1:
        print(decrypt_text(plaintext, n))
    elif crypt == 0:
        print(encrypt_text(plaintext, n))

    a = input("Do you want to continue? (y/n): ")

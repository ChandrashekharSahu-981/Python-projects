alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

print("----------Welcome to CAESAR CIPHER!-----------")
def cipher(direction,text,shift):
        if direction == 'encode':
            encrypted_text = ""
            for char in text:
                if char not in alphabet:
                    encrypted_text += char
                else:   
                    encrypted_text += alphabet[(alphabet.index(char)+shift)%26]
            print(f"Your encrypted message is: {encrypted_text}" )
        elif direction == 'decode':
            decrypted_text = ""
            for char in text:
                if char not in alphabet:
                    decrypted_text += char
                else:
                    decrypted_text += alphabet[(alphabet.index(char)-shift)%26]
            print(f"Your decrypted message is: {decrypted_text}")
        else: 
            print("Invalid direction input!")

value = True
while value:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    cipher(direction,text,shift)

    value=input("Type 'yes' to continue again or 'no' to exit: ").lower()
    if value == 'yes':
        value=True
    elif value == 'no':
        value= False
        print("Thank You!")
    else:
        value=False
        print("Invalid input!")


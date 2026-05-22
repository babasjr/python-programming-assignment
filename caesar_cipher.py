# Caesar Cipher Program

def caesar_encrypt(text, shift):
    """Encrypt text using Caesar Cipher"""
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) + shift - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) + shift - 97) % 26 + 97)
        else:
            result += char  # Preserve spaces and non-letters
    return result

def caesar_decrypt(text, shift):
    """Decrypt text using Caesar Cipher"""
    return caesar_encrypt(text, -shift)

def main():
    print("=== Caesar Cipher Program ===")
    
    while True:
        mode = input("\nChoose mode (encrypt/decrypt/exit): ").strip().lower()
        if mode == 'exit':
            print("Goodbye!")
            break
        if mode not in ['encrypt', 'decrypt']:
            print("Invalid mode! Please choose encrypt, decrypt, or exit.")
            continue
        
        message = input("Enter message: ")
        try:
            shift = int(input("Enter shift value: "))
        except ValueError:
            print("Shift must be a number!")
            continue
        
        if mode == 'encrypt':
            encrypted = caesar_encrypt(message, shift)
            print(f"Encrypted message: {encrypted}")
        else:
            decrypted = caesar_decrypt(message, shift)
            print(f"Decrypted message: {decrypted}")

if __name__ == "__main__":
    main()

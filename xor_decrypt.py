
# Simple XOR Decryption Program

# Ask the user for the XOR key
key = int(input("Enter XOR key: "))

# Ask the user for encrypted text
ciphertext = input("Enter ciphertext (HEX): ")

# Convert hexadecimal into bytes
data = bytes.fromhex(ciphertext)

# Decrypt each byte using XOR
result = ""

for byte in data:
    decrypted_byte = byte ^ key
    result += chr(decrypted_byte)

# Display the decrypted message
print("\nDecrypted message:", result)

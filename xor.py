# Single-byte XOR brute-force solver

ciphertext_hex = (
    "4b595e5f6f695152455875444f4f4e59"
    "754b75414f5357"
)

# Convert hexadecimal into bytes
ciphertext = bytes.fromhex(ciphertext_hex)

# Try all possible single-byte keys
for key in range(256):

    decrypted = bytes(
        byte ^ key for byte in ciphertext
    )

    try:
        plaintext = decrypted.decode("ascii")

        # Display readable results
        if plaintext.isprintable():
            print(f"Key: {key} (0x{key:02x})")
            print(f"Plaintext: {plaintext}")
            print("-" * 40)

    except UnicodeDecodeError:
        continue

# Single-Byte XOR Decryption

## About

This repository contains Python programs for solving and decrypting single-byte XOR ciphertexts.

## Files

- `xor.py` - Tests possible single-byte XOR keys to find readable plaintext.
- `xor_decrypt.py` - Decrypts hexadecimal ciphertext using a key entered by the user.

## Requirements

- Python 3

## How to Run

Open the project folder in your terminal:

```bash
cd ~/mission04
```

Run the decryption program:

```bash
python3 xor_decrypt.py
```

The program will ask for:

1. The XOR key.
2. The ciphertext in hexadecimal format.

It then displays the decrypted message.

## Test Examples

**Example 1:**

```text
Enter XOR key: 42
Enter ciphertext (HEX): 424f464645

Decrypted message: hello
```

**Example 2:**

```text
Enter XOR key: 42
Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357

Decrypted message: astuEC{xor_needs_a_key}
```

These examples show that the program can decrypt different ciphertexts using a supplied key.

## How XOR Works

XOR is a bitwise operation that returns 1 when two bits are different and 0 when they are the same.

The same key can be used for encryption and decryption because:

`(A XOR B) XOR B = A`

## Author

nigussiemebatsion-sys

from main_RSA import RSA
import json

rsa = RSA()

with open("ciphertext_rsa.json", "r") as f:
    cipher = json.load(f)

plaintext = rsa.decrypt(cipher)

print("Plaintext RSA:")
print(plaintext)
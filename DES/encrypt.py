from main_DES import DES

plaintext = """
PANCASILA
1. Ketuhanan Yang Maha Esa
2. Kemanusiaan yang adil dan beradab
3. Persatuan Indonesia
4. Kerakyatan yang dipimpin oleh hikmat kebijaksanaan dalam permusyawaratan perwakilan
5. Keadilan sosial bagi seluruh rakyat Indonesia
"""

key = "133457799BBCDFF1"
des = DES(key)

cipher = des.encrypt(plaintext)
hex_cipher = cipher.hex()

print("Ciphertext (hex):")
print(hex_cipher)
print()

with open("ciphertext.hex", "w") as f:
    f.write(hex_cipher)

print("Cipher saved to ciphertext.hex")
from main_RSA import RSA
import json

plaintext = """
PANCASILA
1. Ketuhanan Yang Maha Esa
2. Kemanusiaan yang adil dan beradab
3. Persatuan Indonesia
4. Kerakyatan yang dipimpin oleh hikmat kebijaksanaan dalam permusyawaratan perwakilan
5. Keadilan sosial bagi seluruh rakyat Indonesia
"""

rsa = RSA()
cipher = rsa.encrypt(plaintext)

with open("ciphertext_rsa.json", "w") as f:
    json.dump(cipher, f)

print("Ciphertext RSA tersimpan:", cipher)
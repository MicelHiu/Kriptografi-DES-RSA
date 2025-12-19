from math import gcd

def modinv(a, m):
    for x in range (1, m):
        if (a * x) % m == 1:
            return x
    raise Exception("Modular inverse does not exist")

class RSA:
    def __init__(self):
        self.p = 61
        self.q = 53
        self.n = self.p * self.q
        self.phi = (self.p - 1) * (self.q - 1)
        self.e = 17
        self.d = modinv(self.e, self.phi)

    def encrypt(self, plaintext: str):
        return [pow(ord(char), self.e, self.n) for char in plaintext]

    def decrypt(self, ciphertext):
        return "".join([chr(pow(char, self.d, self.n)) for char in ciphertext])
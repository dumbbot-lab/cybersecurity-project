from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP


key = RSA.generate(2048)
public_key = key.publickey()

message = b"Hello Mohamed"

cipher = PKCS1_OAEP.new(public_key)
ciphertext = cipher.encrypt(message)

print("Encrypted:", ciphertext)

cipher_dec = PKCS1_OAEP.new(key)
decrypted = cipher_dec.decrypt(ciphertext)

print("Decrypted:", decrypted)

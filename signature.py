from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256

key = RSA.generate(2048)

message = b"Hello Mohamed"

h = SHA256.new(message)

signature = pkcs1_15.new(key).sign(h)

print("Signature created")

try:
    pkcs1_15.new(key.publickey()).verify(h, signature)
    print("Signature valid")
except:
    print("Signature invalid")

from Crypto.Cipher import AES
import base64

message = input("Enter secret message: ")
password = input("Enter password (16 characters): ")

password = password.encode()

cipher = AES.new(password, AES.MODE_EAX)

ciphertext, tag = cipher.encrypt_and_digest(message.encode())

hidden = base64.b64encode(ciphertext).decode()

print("\nHidden Encrypted Message:")
print(hidden)

print("\nDecoding Message...")

cipher2 = AES.new(password, AES.MODE_EAX, nonce=cipher.nonce)

decoded = cipher2.decrypt(base64.b64decode(hidden))

print("Decoded Message:", decoded.decode())
# Activity Unit-3 Steganography
## Name: Dappili Vasavi
## Reg.No : 212223040030
## Date : 14/05/2026

# Introduction

Steganography is a cybersecurity method used to conceal confidential information within another form of data so that the hidden message remains unnoticed. In this project, Python programming and the AES encryption algorithm are combined to securely encode and decode secret messages using a user-defined password.
The project explains how encryption techniques and steganography work together to improve secure digital communication and data protection.

# Objectives
To learn the fundamentals of steganography
To develop a secure message hiding system using Python
To apply AES encryption for safeguarding confidential information
To understand the role of secure communication in cybersecurity practices

# Tools and Technologies Used
Python 3.12.10
PyCryptodome Package
AES (Advanced Encryption Standard) Algorithm
PowerShell / Command Prompt
GitHub for project management

# Installation and Setup Process
## Step 1: Install Python

Python was downloaded and installed from the official Python website.
Version verification command:
```
python --version
```
<img width="1470" height="750" alt="c-1" src="https://github.com/user-attachments/assets/5e830ae4-418b-4eb7-8a87-8e994317a2d9" />

## Step 2: Create Project Directory

A new folder named steganography-project was created to store the project files.


## Step 3: Create and activate Virtual Environment

The following command was used to create and activate a virtual environment:
```
python -m venv venv
venv\Scripts\activate
```
<img width="1475" height="747" alt="c-2" src="https://github.com/user-attachments/assets/c857216f-c6be-4c32-92b5-2962d8dfc0d6" />


## Step 4: Install Required Library

PyCryptodome was installed using pip:
```
pip install pycryptodome
```
<img width="1473" height="743" alt="c-3" src="https://github.com/user-attachments/assets/4196648d-3ac6-4562-a322-6da3f95efeb9" />


## Step 5: Create Python Program File

The Python code was saved in a file named main.py

```
from Crypto.Cipher import AES
import base64

message = input("Enter the secret message: ")
password = input("Enter a 16-character password: ")

password = password.encode()

cipher = AES.new(password, AES.MODE_EAX)

ciphertext, tag = cipher.encrypt_and_digest(message.encode())

encrypted_message = base64.b64encode(ciphertext).decode()

print("\nEncrypted Hidden Message:")
print(encrypted_message)

print("\nDecrypting Message...")

decrypt_cipher = AES.new(password, AES.MODE_EAX, nonce=cipher.nonce)

decrypted_message = decrypt_cipher.decrypt(
    base64.b64decode(encrypted_message)
)

print("Recovered Message:", decrypted_message.decode())
```
## Step 6: Program Output
<img width="1482" height="753" alt="c-4" src="https://github.com/user-attachments/assets/ce833eb2-8b50-4439-b43e-fd44421ea3b4" />

The program accepts a secret message and password from the user, encrypts the message using AES encryption, and displays the encoded text. The encrypted message is then decrypted successfully using the same password to recover the original message.

# Conclusion

The project effectively demonstrated how steganography and encryption techniques can be integrated to achieve secure communication. Using Python and AES encryption, secret messages were encrypted, concealed, and later decrypted safely with password authentication. This experiment provided practical knowledge about cybersecurity mechanisms used for protecting sensitive information and emphasized the significance of ethical use of steganography in cyber law and information security.

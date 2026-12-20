import os
import hashlib
def generate_hash(password, salt):
    return hashlib.pbkdf2_hmac('sha256', password.encode(),salt,100000)

def register():
    user=input("Register your username:\n").lower()
    if user in Users:
        print('This user already exists')
    else:
        password=input('Enter the password you want to register:\n')
        if password == '':
            print('Please, enter a valid password')
            return
        salt=os.urandom(16)
        hash_password = generate_hash(password, salt).hex()
        Users[user]=[salt.hex(), hash_password ]
        with open('users.txt','a', encoding='utf-8') as file:
            file.write(f'{user};{salt.hex()};{hash_password}\n')
        print('User registered successfully')

def login():
    name=input('Insert your username:\n').lower
    key=input('Insert your password:\n')
    if name in Users:
        data = Users[name]
        stored_salt = data[0]
        stored_hash = data[1]
        salt_bytes = bytes.fromhex(stored_salt)
        typed_hash = generate_hash(key, salt_bytes).hex()
        if typed_hash == stored_hash:
            print('Login successful')
        else:
            print('Incorrect password')
    else:
        print('Incorrect username or password')

Users={}

try:
    with open('users.txt', 'r', encoding='utf-8') as file:
        for line in file:
            user, salt, hash_password = line.strip().split(';')
            Users[user] = [salt, hash_password]
except FileNotFoundError:
    pass

from pwdlib import PasswordHash
Password_hash = PasswordHash.recommended()

def hash_password(Passsword:str):
    return Password_hash.hash(Password)


def verify_password(plain_password:str , hashed_password:str):
    return Password_hash.verify(plain_password,hashed_password)
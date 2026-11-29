from datetime import datetime, timedelta, timezone

 

import bcrypt

import jwt

 

SECRET = "bootcamp-demo-secret-key-32-characters-or-more"

 

def hash_password(plain):

    salt = bcrypt.gensalt()

    return bcrypt.hashpw(plain.encode(), salt).decode()

 

def verify_password(plain, hashed):

    return bcrypt.checkpw(plain.encode(), hashed.encode())

 

def make_token(email):

    now = datetime.now(timezone.utc)

    exp = now + timedelta(minutes=30)

    payload = {"sub": email, "exp": exp}

    return jwt.encode(payload, SECRET, algorithm="HS256")

 

print(hash_password("somepwd"))
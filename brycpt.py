import bcrypt

def hash_password(plain):
    salt = bcrypt.gensalt()
    print(f"salt is {salt}")

    return bcrypt.hashpw(plain.encode(), salt).decode()

def verify_password(plain, hashed):
    return bcrypt.checkpw(plain.encode(), hashed.encode())

h1 = hash_password("secret123")
print(h1)
h2 = hash_password("secret123")
print(h2)
print(h1 == h2)

print(verify_password("secret123", h1))

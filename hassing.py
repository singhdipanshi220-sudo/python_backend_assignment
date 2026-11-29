import hashlib

def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()

a = sha("neetu123")
print(a)
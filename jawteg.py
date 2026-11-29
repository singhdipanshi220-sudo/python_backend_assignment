import jwt

from datetime import datetime, timedelta, timezone

SECRET = "change-this-to-a-long-random-string=123"

def make_token(email):
    now = datetime.now(timezone.utc)
    exp = now + timedelta(minutes=30)
    payload = {"sub": email, "exp": exp}
    return jwt.encode(payload, SECRET, algorithm="HS256")

token = make_token("asha@gmail.com")
print(token)
data = jwt.decode(token,SECRET, algorithms=["HS256"])
print(data)
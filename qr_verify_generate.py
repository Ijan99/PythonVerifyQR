import qrcode
import csv

username = input("Enter username: ")

token = None

with open("users.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["username"] == username:
            token = row["token"]
            break

if token is None:
    print("User not found!")
else:
    img = qrcode.make(token)
    img.save(username + "_login.png")
    print(f"Login QR created for {username}")

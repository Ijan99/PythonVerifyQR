import cv2
from pyzbar.pyzbar import decode
import csv

cap = cv2.VideoCapture(0)
print("Show login QR. Press 'q' to quit.")

valid_tokens = {}

with open("users.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        valid_tokens[row["token"]] = row["username"]

while True:
    success, frame = cap.read()

    for code in decode(frame):
        scanned_token = code.data.decode("utf-8")

        if scanned_token in valid_tokens:
            print(f"ACCESS GRANTED ✅ Welcome {valid_tokens[scanned_token]}")
        else:
            print("ACCESS DENIED ❌ Unknown QR")

    cv2.imshow("Login Scanner", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

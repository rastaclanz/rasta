import requests
import os

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send_test_message():
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": "Tes koneksi bot berhasil!"}
    r = requests.post(url, data=payload)
    print(r.json())

if __name__ == "__main__":
    send_test_message()

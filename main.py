import os
import requests

TG_TOKEN = os.getenv("TG_TOKEN")
TG_CHAT_ID = os.getenv("TG_CHAT_ID")

def send_signal(text):
    url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
    payload = {"chat_id": TG_CHAT_ID, "text": text}
    r = requests.post(url, json=payload)
    return r.ok

if __name__ == "__main__":
    if send_signal("✅ Render bot test message"):
        print("Message sent successfully!")
    else:
        print("Failed to send message.")

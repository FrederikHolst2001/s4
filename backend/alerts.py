
import os, requests

TOKEN=os.environ.get("TELEGRAM_TOKEN")
CHAT=os.environ.get("TELEGRAM_CHAT_ID")

def send_alert(msg):
    if not TOKEN or not CHAT:
        return
    try:
        url=f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        requests.post(url,data={
            "chat_id":CHAT,
            "text":msg
        },timeout=10)
    except:
        pass

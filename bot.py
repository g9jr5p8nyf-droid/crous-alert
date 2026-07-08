import os
import time
import requests
from telegram import Bot

TOKEN = os.environ.get("TELEGRAM_TOKEN")
bot = Bot(token=TOKEN)

CHAT_ID = os.environ.get("CHAT_ID")

def check_crous():
    # On mettra ici la surveillance du CROUS
    return []

def send_alert(message):
    bot.send_message(chat_id=CHAT_ID, text=message)

while True:
    logements = check_crous()

    for logement in logements:
        send_alert(f"🏠 Nouveau logement CROUS trouvé : {logement}")

    time.sleep(120)

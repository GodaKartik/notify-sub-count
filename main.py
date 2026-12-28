import requests
import os

def get_sub_count():

    channel_url = os.environ["CHANNEL_URL"]

    try:
        res = requests.get(channel_url, timeout=30)
        res.raise_for_status()

        subs = res.text.split("subscribers")[0].split('"')[-1]

    except Exception:
        subs = "Unable to fetch at the moment"

    TOKEN = os.environ["TOKEN_TG_BOT"]
    CHAT_ID = os.environ["TG_CHAT_ID"]

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": f"You have {subs} subscribers"
    }, timeout=30)


get_sub_count()

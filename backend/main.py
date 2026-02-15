
import sys, os, time, threading

sys.path.append(os.path.dirname(__file__))

from flask import Flask, jsonify
from scraper_dba import scrape_dba
from scraper_facebook import scrape_facebook
from signal_engine import calculate_profit, profit_score
from db import init_db, save_deal, get_deals
from alerts import send_alert

SCAN_INTERVAL = 60

app = Flask(__name__)

init_db()

def scanner():
    while True:
        try:
            deals = []
            deals.extend(scrape_dba())
            deals.extend(scrape_facebook())

            for deal in deals:

                deal = calculate_profit(deal)

                if not deal:
                    continue

                score = profit_score(deal)

                deal["score"] = score

                if deal["profit"] >= 50:

                    save_deal(deal)

                    send_alert(
                        f"PROFIT ALERT\n"
                        f"{deal['profit']} kr profit\n"
                        f"Score: {score}/100\n"
                        f"{deal['title']}"
                    )

                    print("ALERT:", deal["profit"], deal["title"])

        except Exception as e:
            print("Scanner error:", e)

        time.sleep(SCAN_INTERVAL)

@app.route("/api/deals")
def api():
    return jsonify(get_deals())

threading.Thread(target=scanner, daemon=True).start()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

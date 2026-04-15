from flask import Flask, request, jsonify
from twilio.twiml.messaging_response import MessagingResponse
import sqlite3
import os

app = Flask(__name__)

# ---------------- DB SETUP ----------------
def init_db():
    conn = sqlite3.connect("leads.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS leads
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  message TEXT)''')
    conn.commit()
    conn.close()

init_db()

def save_lead(msg):
    conn = sqlite3.connect("leads.db")
    c = conn.cursor()
    c.execute("INSERT INTO leads (message) VALUES (?)", (msg,))
    conn.commit()
    conn.close()

# ---------------- BOT LOGIC ----------------
def get_reply(msg):
    msg = msg.lower()

    if "hi" in msg or "hello" in msg:
        return "Hello 👋 Welcome! Reply:\n1️⃣ Services\n2️⃣ Pricing\n3️⃣ Talk to human"

    elif msg == "1":
        return "We offer:\n- Website Development\n- WhatsApp Bots\n- Automation"

    elif msg == "2":
        return "Pricing starts from ₹1999 💰"

    elif msg == "3":
        return "Our team will contact you shortly ☎️"

    else:
        return "Please choose:\n1️⃣ Services\n2️⃣ Pricing\n3️⃣ Support"

# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return "Bot is running ✅"

@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    incoming_msg = request.form.get("Body")

    print("Incoming:", incoming_msg)

    save_lead(incoming_msg)

    reply = get_reply(incoming_msg)

    resp = MessagingResponse()
    resp.message(reply)

    return str(resp)

# ---------------- RUN ----------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
from flask import Flask, render_template, request, send_from_directory, redirect
from logging.handlers import RotatingFileHandler
import logging
import requests
import re
from datetime import datetime

app = Flask(__name__)
app.secret_key = "honeypot_secret_key_2024"

DISCORD_WEBHOOK = "https://discord.com/api/webhooks/1499113090191724705/u54YvA_KFVe-Pqx5VlwbBu98XC9Z1AGb2rBZ3DG5y0E2i0YwDeKt79CKIIynhtzHwoxh"

# Track login attempts per IP
login_attempts = {}

# Logger
logging_format = logging.Formatter("%(message)s")
http_logger = logging.getLogger("HTTPLogger")
http_logger.setLevel(logging.INFO)
http_handler = RotatingFileHandler("http_audit.log", maxBytes=2000, backupCount=5)
http_handler.setFormatter(logging_format)
http_logger.addHandler(http_handler)

def send_discord_alert(title, message, color=0xff0000):
    try:
        payload = {
            "embeds": [{
                "title": title,
                "description": message,
                "color": color,
                "footer": {"text": "HoneyPot Alert System 🍯"}
            }]
        }
        requests.post(DISCORD_WEBHOOK, json=payload)
    except Exception as e:
        print(f"Discord error: {e}")

def detect_xss(value):
    xss_patterns = [
        r'<script.*?>',
        r'javascript:',
        r'on\w+\s*=',
        r'<img.*?onerror',
        r'<iframe',
        r'alert\s*\(',
        r'document\.cookie',
        r'<svg.*?onload',
    ]
    for pattern in xss_patterns:
        if re.search(pattern, value, re.IGNORECASE):
            return True
    return False

def detect_sqli(value):
    sqli_patterns = [
        r"'\s*or\s*'?\d+",
        r"'\s*or\s*1\s*=\s*1",
        r"--\s*$",
        r";\s*drop\s+table",
        r"union\s+select",
        r"'\s*;\s*",
        r"1\s*=\s*1",
        r"admin'--",
        r"'\s*or\s*'\w+'\s*=\s*'\w+",
        r"sleep\s*\(",
        r"benchmark\s*\(",
        r"xp_cmdshell",
    ]
    for pattern in sqli_patterns:
        if re.search(pattern, value, re.IGNORECASE):
            return True
    return False

@app.route("/")
def login():
    return render_template("bank_login.html")

@app.route("/wp-login", methods=["POST"])
def wp_login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    ip = request.remote_addr
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Track attempts per IP
    if ip not in login_attempts:
        login_attempts[ip] = 0
    login_attempts[ip] += 1
    attempts = login_attempts[ip]

    # Log everything
    http_logger.info(
        f"[{time}] IP: {ip} | Attempt: {attempts} | "
        f"Username: {username} | Password: {password}"
    )
    print(f"[{time}] IP: {ip} | Attempt #{attempts} | User: {username} | Pass: {password}")

    # ─── DETECT XSS ───────────────────────────────────────
    if detect_xss(username) or detect_xss(password):
        send_discord_alert(
            "🚨 XSS ATTACK DETECTED!",
            f"**IP:** `{ip}`\n"
            f"**Time:** `{time}`\n"
            f"**Username:** `{username}`\n"
            f"**Password:** `{password}`\n"
            f"**Attempt #:** `{attempts}`\n"
            f"**Verdict:** Tried XSS on us 😂 rickrolled!",
            color=0x9b59b6
        )
        return redirect("/rickroll")

    # ─── DETECT SQL INJECTION ─────────────────────────────
    if detect_sqli(username) or detect_sqli(password):
        send_discord_alert(
            "💉 SQL INJECTION DETECTED!",
            f"**IP:** `{ip}`\n"
            f"**Time:** `{time}`\n"
            f"**Username:** `{username}`\n"
            f"**Password:** `{password}`\n"
            f"**Attempt #:** `{attempts}`\n"
            f"**Verdict:** Tried SQL injection bestie 💀",
            color=0xe74c3c
        )
        return redirect("/hacked")

    # ─── 5+ LOGIN ATTEMPTS ────────────────────────────────
    if attempts >= 5:
        send_discord_alert(
            "🔥 BRUTE FORCE DETECTED!",
            f"**IP:** `{ip}`\n"
            f"**Time:** `{time}`\n"
            f"**Username:** `{username}`\n"
            f"**Password:** `{password}`\n"
            f"**Attempt #:** `{attempts}` 🚨\n"
            f"**Verdict:** Brute forcing us lmaooo 💀",
            color=0xff6600
        )
        return redirect("/fbi")

    # ─── NORMAL LOGIN — keep them trying! ─────────────────
    send_discord_alert(
        "🏦 BANK HONEYPOT LOGIN ATTEMPT!",
        f"**IP:** `{ip}`\n"
        f"**Time:** `{time}`\n"
        f"**Username:** `{username}`\n"
        f"**Password:** `{password}`\n"
        f"**Attempt #:** `{attempts}`\n"
        f"**Verdict:** Logging quietly 😈",
        color=0x00aaff
    )
    return render_template("bank_login.html", error="Invalid credentials. Please try again.")

# ─── PRANK PAGES ──────────────────────────────────────────
@app.route("/rickroll")
def rickroll():
    return render_template("rickroll.html")

@app.route("/fbi")
def fbi():
    return render_template("fbi_popup.html")

@app.route("/hacked")
def hacked():
    return render_template("hacked.html")

# ─── VIDEO ROUTES ─────────────────────────────────────────
@app.route("/video/brute")
def video_brute():
    return send_from_directory(".", "house_properties.mp4")

@app.route("/video/xss")
def video_xss():
    return send_from_directory(".", "longgrip.mp4")

@app.route("/video/sqli")
def video_sqli():
    return send_from_directory(".", "deal.mp4")

if __name__ == "__main__":
    app.run(debug=True, port=5001)
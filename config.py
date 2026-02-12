import os
from datetime import timedelta

# Bot Configuration
BOT_TOKEN = "8449940368:AAHMitCuKMjgALqowcvkSEQZdhc36vhf6Fo"
ADMIN_IDS = [7475964655]  # Your Telegram ID
WEBHOOK_URL = "https://rkxxrakiv.edgeone.app/"

# Database
DATABASE = "phishing.db"

# Phishing Settings
OTP_LENGTH = 6
OTP_EXPIRY = timedelta(minutes=5)
MAX_ATTEMPTS = 3

# Templates
TEMPLATES = {
    "login": "telegram_login.html",
    "security": "telegram_security.html",
    "verify": "telegram_verify.html"
}

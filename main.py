import os
import requests
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Read API key
API_KEY = os.getenv("API_KEY")

# Check if API key exists
if not API_KEY:
    print("❌ API Key not found!")
    exit()

# User input
from_currency = input("Enter From Currency (e.g. USD): ").upper()
to_currency = input("Enter To Currency (e.g. INR): ").upper()

try:
    amount = float(input("Enter Amount: "))
except ValueError:
    print("❌ Please enter a valid amount.")
    exit()

# API URL
url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{from_currency}"

try:
    response = requests.get(url)
    data = response.json()

    if data.get("result") == "success":

        if to_currency in data["conversion_rates"]:

            exchange_rate = data["conversion_rates"][to_currency]
            converted_amount = amount * exchange_rate

            print("\n========== Currency Converter ==========")
            print(f"From Currency : {from_currency}")
            print(f"To Currency   : {to_currency}")
            print(f"Amount        : {amount}")
            print(f"Exchange Rate : {exchange_rate}")
            print(f"Converted     : {converted_amount:.2f} {to_currency}")
            print("========================================")

        else:
            print("❌ Invalid destination currency.")

    else:
        print("❌ API Error:")
        print(data)

except requests.exceptions.RequestException:
    print("❌ Network Error. Please check your internet connection.")
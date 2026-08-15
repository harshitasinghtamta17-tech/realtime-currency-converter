import requests
import os

# Set your API key as an environment variable before running:
#   Windows (PowerShell):  $env:OPENEXCHANGE_API_KEY="your_key_here"
#   Mac/Linux:              export OPENEXCHANGE_API_KEY="your_key_here"
API_KEY = os.environ.get("OPENEXCHANGE_API_KEY")
BASE_URL = "https://openexchangerates.org/api/latest.json"

if not API_KEY:
    raise SystemExit("❌ Missing API key. Set OPENEXCHANGE_API_KEY as an environment variable first.")

def get_exchange_rates():
    try:
        response = requests.get(BASE_URL, params={"app_id": API_KEY})
        response.raise_for_status()
        data = response.json()
        return data.get("rates", {})
    except requests.exceptions.RequestException as e:
        print("❌ Error fetching exchange rates:", e)
        return None

def currency_converter():
    print("\n💱 Currency Converter")
    print("Example currency codes: USD, INR, EUR, GBP, JPY, AUD\n")

    rates = get_exchange_rates()
    if not rates:
        print("❌ Could not retrieve rates. Exiting...")
        return

    try:
        amount = float(input("Enter amount: "))
        from_currency = input("From currency (e.g., USD): ").upper()
        to_currency = input("To currency (e.g., INR): ").upper()

        # Validate currency codes
        if from_currency not in rates:
            print(f"❌ Invalid currency code: {from_currency}")
            return
        if to_currency not in rates:
            print(f"❌ Invalid currency code: {to_currency}")
            return

        # Conversion formula
        converted_amount = (amount / rates[from_currency]) * rates[to_currency]

        print(f"\n✅ {amount} {from_currency} = {converted_amount:.2f} {to_currency}")

    except ValueError:
        print("❌ Please enter a valid numeric amount.")

# Run the converter
currency_converter()

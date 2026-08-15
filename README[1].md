# Real-Time Currency Converter

A command-line currency converter that pulls live exchange rates from the Open Exchange Rates API.

## What it does

- Fetches current exchange rates for all supported currencies
- Prompts the user for an amount, a source currency, and a target currency
- Validates the currency codes against the live rate list
- Calculates and prints the converted amount

## Tech used

- Python 3
- `requests`
- [Open Exchange Rates API](https://openexchangerates.org/)

## Setup

This project requires a free API key from Open Exchange Rates. **Do not hardcode your key in the script** — set it as an environment variable instead:

```bash
# Mac/Linux
export OPENEXCHANGE_API_KEY="your_key_here"

# Windows (PowerShell)
$env:OPENEXCHANGE_API_KEY="your_key_here"
```

## How to run

```bash
pip install requests
python currency_converter.py
```

## Example

```
💱 Currency Converter
Example currency codes: USD, INR, EUR, GBP, JPY, AUD

Enter amount: 100
From currency (e.g., USD): USD
To currency (e.g., INR): INR

✅ 100.0 USD = 8320.45 INR
```

## What I learned

Working with a real third-party API — handling network failures, validating user input against live data rather than a fixed list, and (the hard way) why API keys should never be committed to source code.

## Possible improvements

- Cache rates locally to reduce API calls
- Support batch conversions
- Add a simple GUI or web front end

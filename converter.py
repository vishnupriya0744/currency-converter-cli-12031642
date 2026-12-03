import sys

def convert_currency(amount, from_curr, to_curr):
    # Mock exchange rates relative to 1 USD
    rates = {
        "USD": 1.0,
        "EUR": 0.92,
        "GBP": 0.79,
        "JPY": 151.62,
        "INR": 83.34
    }

    if from_curr not in rates or to_curr not in rates:
        return None

    # Convert input to USD then to target currency
    usd_amount = amount / rates[from_curr]
    converted = usd_amount * rates[to_curr]
    return round(converted, 2)

def main():
    print("--- Currency Converter ---")
    try:
        amount_str = input("Enter amount: ")
        amount = float(amount_str)
        
        from_curr = input("From currency (USD, EUR, GBP, JPY, INR): ").upper().strip()
        to_curr = input("To currency (USD, EUR, GBP, JPY, INR): ").upper().strip()

        result = convert_currency(amount, from_curr, to_curr)

        if result is not None:
            print(f"\n✅ {amount} {from_curr} is equal to {result} {to_curr}")
        else:
            print("\n❌ Invalid currency code entered.")
    except ValueError:
        print("\n❌ Please enter a valid numerical amount.")

if __name__ == "__main__":
    main()
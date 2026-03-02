import requests

def get_exchange_rate(base_currency, target_currency):
    url = f"https://open.er-api.com/v6/latest/{base_currency}"
    
    try:
        response = requests.get(url)
        data = response.json()
    except:
        print("Error connecting to API.")
        return None

    if data["result"] != "success":
        print("Invalid base currency.")
        return None

    rates = data["rates"]

    if target_currency not in rates:
        print("Invalid target currency.")
        return None

    return rates[target_currency]


def convert_currency():
    print("💱 Real-Time Currency Converter")

    base = input("Enter base currency (e.g., USD): ").upper()
    target = input("Enter target currency (e.g., INR): ").upper()

    try:
        amount = float(input("Enter amount to convert: "))
    except ValueError:
        print("Invalid amount.")
        return

    rate = get_exchange_rate(base, target)

    if rate:
        converted = amount * rate
        print(f"\nExchange Rate: 1 {base} = {rate:.4f} {target}")
        print(f"{amount} {base} = {converted:.2f} {target}")


if __name__ == "__main__":
    convert_currency()
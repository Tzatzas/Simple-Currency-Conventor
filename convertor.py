import requests

CYAN = '\033[96m'
BOLD = '\033[1m'
GREEN = '\033[92m'
RED = '\033[91m'
RESET = '\033[0m'
ITALIC = '\033[3m'

def convert_currency():
    print(f"---  {GREEN}{BOLD}Simple Currency Converter  {RESET}---")
    
    # 1. Get user input
    try:
        amount = float(input("Enter amount: "))
        from_curr = input("From currency (e.g., USD, EUR, GBP): ").upper()
        to_curr = input("To currency (e.g., EUR, GBP, JPY): ").upper()
        
        # 2. Call the Frankfurter API
        # Documentation: https://www.frankfurter.app/docs/
        url = f"https://api.frankfurter.app/latest?amount={amount}&from={from_curr}&to={to_curr}"
        
        response = requests.get(url)
        data = response.json()
        
        # 3. Process and display result
        if response.status_code == 200:
            converted_amount = data['rates'][to_curr]
            print(f"{CYAN}{BOLD}\n {amount} {from_curr} is equal to:{RESET} {ITALIC}{BOLD}{converted_amount:.2f} {to_curr}")
        else:
            print(f"\n {RED}{BOLD}Error: {data.get('message', 'Invalid currency code.')}{RESET}")
            
    except ValueError:
        print(f"\n {RED}{BOLD}Please enter a valid number for the amount.{RESET}")
    except Exception as e:
        print(f"\n {RED}{BOLD}Something went wrong:{RESET} {e}")

if __name__ == "__main__":
    convert_currency()
# A simple Python automation script to convert USD to Nigerian Naira (NGN)
# Great for checking exchange rates quickly!

def convert_usd_to_ngn(usd_amount, exchange_rate):
    return usd_amount * exchange_rate

# Example setup
current_rate = 1480.00  # Example rate
usd_to_convert = 100

naira_result = convert_usd_to_ngn(usd_to_convert, current_rate)

print(f"${usd_to_convert} USD is approximately ₦{naira_result:,.2f} NGN")

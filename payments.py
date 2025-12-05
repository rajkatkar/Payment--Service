def charge_card(amount, currency="INR"):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    return f"Charged {amount} {currency} successfully"


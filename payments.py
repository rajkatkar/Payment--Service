def refund(amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    return f"Refunded {amount} successfully"


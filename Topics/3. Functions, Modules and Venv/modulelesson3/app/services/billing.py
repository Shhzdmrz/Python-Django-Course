from app.utils.currency import format_price

def generate_bill(amount):
    return f"Total: {format_price(amount)}"
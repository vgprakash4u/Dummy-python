from config import APP_NAME, VERSION
from models import Product
from utils import calculate_total, format_price


def run_app():
    print(f"Starting {APP_NAME} v{VERSION}...\n")

    item = Product(id=101, name="Wireless Mouse", price=29.99, stock=15)

    if item.is_available():
        qty = 2
        total = calculate_total(item.price, qty)
        print(f"Item: {item.name}")
        print(f"Quantity: {qty}")
        print(f"Total (with tax): {format_price(total)}")
    else:
        print(f"{item.name} is out of stock.")


if __name__ == "__main__":
    run_app()

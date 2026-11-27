
import json
from pathlib import Path

# Find the project's root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate the product database
PRODUCTS_FILE = BASE_DIR / "data" / "products.json"


def get_product_price(product_name):
    """Find a product and return its price."""

    # Read the product database
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as file:
        products = json.load(file)

    # Normalize the search input
    search_name = product_name.lower().strip()

    # Check whether the product exists
    if search_name in products:
        return {
            "success": True,
            "product": products[search_name]
        }

    # Product not found
    return {
        "success": False,
        "message": f"Product '{product_name}' was not found."
    }

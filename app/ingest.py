import requests
from datetime import date

from app.core.db import SessionLocal
from app.models.products import Set, Category

BASE_URL = "https://tcgcsv.com/tcgplayer"

# TCG CSV copy pasted example

if __name__ == "__main__":
    one_piece_category = '3'

    r = requests.get(f"https://tcgcsv.com/tcgplayer/{one_piece_category}/groups")
    all_groups = r.json()['results']

    for group in all_groups:
        group_id = group['groupId']
        r = requests.get(f"https://tcgcsv.com/tcgplayer/{pokemon_category}/{group_id}/products")
        products = r.json()['results']

        for product in products:
        # Process product information
            print(f"{product['productId']} - {product['name']}")

        r = requests.get(f"https://tcgcsv.com/tcgplayer/{pokemon_category}/{group_id}/prices")
        prices = r.json()['results']

        for price in prices:
        # Process prices
            print(f"{price['productId']} - {price['subTypeName']} - {price['midPrice']}")

        break # Only process the first group and break for testing

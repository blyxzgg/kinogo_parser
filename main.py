import json
from pprint import pprint

from site_parser.category import CategoryParser
from site_parser.detail import DetailParser

def main():
    category_parser = CategoryParser()
    categories = category_parser.get_categories()

    detail_parser = DetailParser()
    detail_items = detail_parser.get_categories_items(categories)
    pprint(detail_items)

main()
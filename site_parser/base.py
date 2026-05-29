import bs4
import requests


class BaseParser:
    @staticmethod
    def get_soup(url: str) -> bs4.BeautifulSoup:
        response = requests.get(url)
        response.raise_for_status()
        return bs4.BeautifulSoup(response.text, 'html.parser')

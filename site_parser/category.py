from .base import BaseParser
from config import BASE_URL

class CategoryParser(BaseParser):
    def get_categories(self) -> list[dict[str, str]]:
        soup = self.get_soup(url=BASE_URL)
        ul_wrapper = soup.find('ul', class_='carou__menu')
        ul_links = ul_wrapper.find_all('a')
        result = []
        for item in ul_links:
            text = item.get_text()
            href = item.get('href')
            result.append({
                'name': text,
                'url': BASE_URL + href
            })
        return result
from .base import BaseParser
import json
from config import BASE_URL
import bs4

import json


class DetailParser(BaseParser):
    def get_categories_items(self, categories: list):
        result = []
        for category in categories:
            soup = self.get_soup(url=category['url'])

            if soup.find('div', id='dle-content') is None:
                continue

            wrapper_items = soup.find('div', id='dle-content').find_all('div', class_='card')

            for item in wrapper_items:
                title = item.find('div', class_='card__title').find('a').get_text()
                quality = item.find('ul', class_='card__list').find('li',
                                                                    class_='pmovie__header-list--accent').get_text()
                descr = item.find('p', class_='card__text').get_text()
                block = item.find_all('div', class_='card__meta')
                views = block[0].get_text()
                comments = block[1].get_text()
                date = block[2].get_text()
                img = item.find('div', class_='card__img').find('img').get('data-src')
                detail = item.find('div', class_='card__img').get('data-href')
                result.append({
                    'title': title,
                    'quality': quality,
                    'descr': descr,
                    'views': views,
                    'comments': comments,
                    'date': date,
                    'img': img,
                    'detail': detail
                })

        with open("data.json", mode="w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=4)

        return result
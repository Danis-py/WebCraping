import requests
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']
URL = 'https://habr.com/ru/articles/'

response = requests.get(URL)

soup = BeautifulSoup(response.text, features='lxml')

articles = soup.find_all('article', class_='tm-articles-list__item')

for article in articles:
    preview_text = article.text.lower()

    if any(keyword in preview_text for keyword in KEYWORDS):

        post_time = article.find('time')['title']

        title_element = article.find('a', class_='tm-title__link')
        title = title_element.text.strip()

        relative_link = title_element['href']
        link = f"{URL}{relative_link}"

        print(f"{post_time} - {title} - {link}")
import requests
from bs4 import BeautifulSoup
from src.database import DatabaseRepository

class ForumParser:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

    def parse_page(self, url: str) -> list[dict]:
        response = requests.get(url, headers=self.headers, timeout=10)
        response.raise_for_status()
        return self.parse_html(response.text)

    def parse_html(self, html_content: str) -> list[dict]:
        soup = BeautifulSoup(html_content, 'html.parser')
        parsed_data = []
        comment_rows = soup.find_all('tr', class_='comtr')

        for row in comment_rows:
            comment_id = row.get('id')
            if not comment_id or not comment_id.isdigit():
                continue

            author_tag = row.find('a', class_='hnuser')
            name = author_tag.text.strip() if author_tag else "Unknown"

            text_tag = row.find('div', class_='commtext')
            message = text_tag.decode_contents().strip() if text_tag else ""

            parsed_data.append({
                'id': int(comment_id),
                'name': name,
                'message': message
            })
        return parsed_data

    def save_to_db(self, parsed_data: list[dict], repository: DatabaseRepository):
        for item in parsed_data:
            try:
                repository.add(item['id'], item['name'], item['message'])
            except Exception as e:
                print(f"Пропущен ID {item['id']}: {e}")

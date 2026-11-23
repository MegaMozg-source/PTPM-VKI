from src.parser import ForumParser
from src.database import DatabaseRepository


def main():
    repo = DatabaseRepository('real_data.db')
    parser = ForumParser()

    url = 'https://news.ycombinator.com/item?id=1'
    print(f"Парсим страницу: {url} ...")

    try:
        data = parser.parse_page(url)
        print(f"Успешно найдено комментариев: {len(data)}")
        parser.save_to_db(data, repo)
        print("Данные сохранены в базу real_data.db")

        if data:
            print("\nПример записи из базы:")
            print(repo.get_by_id(data[0]['id']))
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == '__main__':
    main()
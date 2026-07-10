import requests


def get_cat_image(text):
    """
    Получает картинку кота с указанным текстом.
    Возвращает содержимое картинки и ее размер.
    """

    url = f"https://cataas.com/cat/says/{text}"

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("Не удалось получить изображение")

    return response.content, len(response.content)
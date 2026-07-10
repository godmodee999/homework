import json

from cataas import get_cat_image
from yadisk import YaUploader


GROUP_NAME = "PYAPI-154"


def main():

    text = input("Введите текст для картинки: ")
    token = input("Введите токен Яндекс.Диска: ")

    uploader = YaUploader(token)

    uploader.create_folder(GROUP_NAME)

    image, size = get_cat_image(text)

    filename = f"{text}.jpg"

    uploader.upload_file(
        f"{GROUP_NAME}/{filename}",
        image
    )

    result = [
        {
            "file_name": filename,
            "size": size
        }
    ]

    with open("result.json", "w", encoding="utf-8") as file:
        json.dump(
            result,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("Готово!")


if __name__ == "__main__":
    main()
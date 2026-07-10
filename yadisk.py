import requests


class YaUploader:

    def __init__(self, token):
        self.token = token

    @property
    def headers(self):
        return {
            "Authorization": f"OAuth {self.token}"
        }

    def create_folder(self, folder_name):

        url = "https://cloud-api.yandex.net/v1/disk/resources"

        params = {
            "path": folder_name
        }

        requests.put(url, headers=self.headers, params=params)

    def get_upload_url(self, disk_path):

        url = "https://cloud-api.yandex.net/v1/disk/resources/upload"

        params = {
            "path": disk_path,
            "overwrite": "true"
        }

        response = requests.get(
            url,
            headers=self.headers,
            params=params
        )

        response.raise_for_status()

        return response.json()["href"]

    def upload_file(self, disk_path, file_bytes):

        upload_url = self.get_upload_url(disk_path)

        response = requests.put(upload_url, data=file_bytes)

        response.raise_for_status()
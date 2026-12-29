from pathlib import Path

import requests


class APIRequester:
    """Базовый класс для GET-запросов к API."""

    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, url=""):
        try:
            response = requests.get(f"{self.base_url}{url}", timeout=10)
            response.raise_for_status()
            return response
        except requests.RequestException:
            print("Возникла ошибка при выполнении запроса")


class SWRequester(APIRequester):
    """Класс для получения данных из SWAPI."""

    def get_sw_categories(self):
        response = self.get("/")
        if response is None:
            return []
        return response.json().keys()

    def get_sw_info(self, sw_type):
        response = self.get(f"/{sw_type}/")
        if response is None:
            return ""
        return response.text


def save_sw_data():
    requester = SWRequester("https://swapi.dev/api")
    Path("data").mkdir(exist_ok=True)

    for category in requester.get_sw_categories():
        with open(f"data/{category}.txt", "w", encoding="utf-8") as file:
            file.write(requester.get_sw_info(category))


if __name__ == "__main__":
    save_sw_data()

import re
import requests


def get_geolocation(ip: str) -> dict | None:
    """
    Получает информацию об IP-адресе с помощью стороннего API
    :param ip: адрес юзера
    :return: словарь с полученными данными
    """
    url = f"http://ip-api.com/json/{ip}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if data.get('status') == 'success':
            return data
        else:
            raise Exception(f"API ошибка: {data.get('message', 'Неизвестная ошибка')}")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: {e}")
        return None
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")
        return None


def print_data_fields(data: dict):
    """
    Вывод данных в консоль в нужном формате
    :param data: информация от API
    """

    def _multiple_items(keys: list):
        return ", ".join([str(data[k]) for k in keys])

    fields = {
        "страна": "country",
        "город": "city",
        "регион": "region",
        "организация": "org",
        "координаты": ["lat", "lon"],
    }

    for output, key in fields.items():
        item = None

        if isinstance(key, list) and all(k in data for k in key):
            item = _multiple_items(key)
        elif not isinstance(key, list) and key in data:
            item = data[key]

        if not item:
            continue

        print(f"{output.capitalize()}: {item}")


def main():
    """ Точка входа в скрипт """
    ip = input("Введите IP-адрес: ").strip()

    if not re.match(r'^(\d{1,3}\.){3}\d{1,3}$', ip):
        print("Ошибка: неверный формат. Используйте IPv4 формат (e.g., 8.8.8.8).")
        exit()

    data = get_geolocation(ip)

    if not data or len(data.keys()) == 0:
        print("Не удалось получить информацию об IP-адресе")
        return

    print_data_fields(data)


if __name__ == "__main__":
    main()

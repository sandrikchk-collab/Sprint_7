import random
import string

import allure
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class _HttpClient:
    """Сессия с таймаутом и повторами: учебный стенд иногда отвечает очень медленно."""
    TIMEOUT = 60

    def __init__(self):
        self.session = requests.Session()
        retry = Retry(total=3, connect=3, read=3, backoff_factor=1,
                      status_forcelist=[502, 503, 504], allowed_methods=frozenset({'GET'}))
        self.session.mount('https://', HTTPAdapter(max_retries=retry))

    def get(self, url, **kwargs):
        return self.session.get(url, timeout=self.TIMEOUT, **kwargs)

    def post(self, url, **kwargs):
        return self.session.post(url, timeout=self.TIMEOUT, **kwargs)

    def put(self, url, **kwargs):
        return self.session.put(url, timeout=self.TIMEOUT, **kwargs)

    def delete(self, url, **kwargs):
        return self.session.delete(url, timeout=self.TIMEOUT, **kwargs)


http = _HttpClient()

from data import Urls, OrderData


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_payload():
    return {
        'login': generate_random_string(),
        'password': generate_random_string(),
        'firstName': generate_random_string(),
    }


class CourierApi:

    @staticmethod
    @allure.step('Создать курьера')
    def create(payload):
        return http.post(Urls.COURIER, json=payload)

    @staticmethod
    @allure.step('Залогинить курьера')
    def login(payload):
        return http.post(Urls.COURIER_LOGIN, json=payload)

    @staticmethod
    @allure.step('Удалить курьера с id {courier_id}')
    def delete(courier_id):
        return http.delete(f'{Urls.COURIER}/{courier_id}')

    @staticmethod
    @allure.step('Отправить запрос на удаление курьера без id')
    def delete_without_id():
        return http.delete(f'{Urls.COURIER}/')

    @staticmethod
    @allure.step('Получить id курьера по логину и паролю')
    def get_id(login, password):
        response = http.post(Urls.COURIER_LOGIN, json={'login': login, 'password': password})
        if response.status_code == 200:
            return response.json()['id']
        return None

    @staticmethod
    @allure.step('Удалить курьера по логину и паролю, если он был создан')
    def delete_by_credentials(login, password):
        courier_id = CourierApi.get_id(login, password)
        if courier_id is not None:
            CourierApi.delete(courier_id)


class OrderApi:

    @staticmethod
    @allure.step('Создать заказ с цветом {color}')
    def create(color=None):
        payload = dict(OrderData.BASE_ORDER)
        if color is not None:
            payload['color'] = color
        return http.post(Urls.ORDERS, json=payload)

    @staticmethod
    @allure.step('Получить список заказов')
    def get_list(params=None):
        return http.get(Urls.ORDERS, params=params)

    @staticmethod
    @allure.step('Получить заказ по треку {track}')
    def get_by_track(track):
        return http.get(Urls.ORDER_TRACK, params={'t': track})

    @staticmethod
    @allure.step('Получить заказ без номера')
    def get_without_track():
        return http.get(Urls.ORDER_TRACK)

    @staticmethod
    @allure.step('Принять заказ {order_id} курьером {courier_id}')
    def accept(order_id, courier_id=None):
        params = {'courierId': courier_id} if courier_id is not None else None
        return http.put(f'{Urls.ORDER_ACCEPT}/{order_id}', params=params)

    @staticmethod
    @allure.step('Принять заказ без id заказа курьером {courier_id}')
    def accept_without_order_id(courier_id):
        return http.put(f'{Urls.ORDER_ACCEPT}/', params={'courierId': courier_id})

    @staticmethod
    @allure.step('Отменить заказ с треком {track}')
    def cancel(track):
        return http.put(Urls.ORDER_CANCEL, params={'track': track})

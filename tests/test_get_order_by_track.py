import allure

from data import Messages, NON_EXISTENT_ID
from helpers import OrderApi


@allure.feature('Получить заказ по его номеру')
class TestGetOrderByTrack:

    @allure.title('Успешный запрос возвращает объект с заказом')
    def test_get_order_by_track_returns_order(self, created_order):
        response = OrderApi.get_by_track(created_order['track'])
        order = response.json()['order']

        assert response.status_code == 200
        assert order['track'] == created_order['track']
        assert 'id' in order

    @allure.title('Запрос без номера заказа возвращает ошибку')
    def test_get_order_without_track_bad_request(self):
        response = OrderApi.get_without_track()

        assert response.status_code == 400
        assert response.json()['message'] == Messages.SEARCH_NOT_ENOUGH_DATA

    @allure.title('Запрос с несуществующим заказом возвращает ошибку')
    def test_get_non_existent_order_not_found(self):
        response = OrderApi.get_by_track(NON_EXISTENT_ID)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ORDER_NOT_FOUND

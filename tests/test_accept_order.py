import allure

from data import Messages, NON_EXISTENT_ID
from helpers import OrderApi


@allure.feature('Принять заказ')
class TestAcceptOrder:

    @allure.title('Успешный запрос возвращает ok: true')
    def test_accept_order_success(self, registered_courier, created_order):
        response = OrderApi.accept(created_order['id'], registered_courier['id'])

        assert response.status_code == 200
        assert response.json() == {'ok': True}

    @allure.title('Без id курьера — ошибка "Недостаточно данных для поиска"')
    def test_accept_order_without_courier_id_bad_request(self, created_order):
        response = OrderApi.accept(created_order['id'])

        assert response.status_code == 400
        assert response.json()['message'] == Messages.SEARCH_NOT_ENOUGH_DATA

    @allure.title('С неверным id курьера — ошибка "Курьера с таким id не существует"')
    def test_accept_order_with_wrong_courier_id_not_found(self, created_order):
        response = OrderApi.accept(created_order['id'], NON_EXISTENT_ID)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ACCEPT_COURIER_NOT_FOUND

    @allure.title('Без id заказа — ошибка 404 Not Found')
    @allure.description('В документации указан код 400, фактически сервер возвращает 404 "Not Found."')
    def test_accept_order_without_order_id_not_found(self, registered_courier):
        response = OrderApi.accept_without_order_id(registered_courier['id'])

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ROUTE_NOT_FOUND

    @allure.title('С неверным id заказа — ошибка "Заказа с таким id не существует"')
    def test_accept_order_with_wrong_order_id_not_found(self, registered_courier):
        response = OrderApi.accept(NON_EXISTENT_ID, registered_courier['id'])

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ACCEPT_ORDER_NOT_FOUND

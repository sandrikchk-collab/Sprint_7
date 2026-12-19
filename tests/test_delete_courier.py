import allure

from data import Messages, NON_EXISTENT_ID
from helpers import CourierApi


@allure.feature('Удаление курьера')
class TestDeleteCourier:

    @allure.title('Успешное удаление курьера возвращает ok: true')
    def test_delete_courier_success(self, registered_courier):
        response = CourierApi.delete(registered_courier['id'])

        assert response.status_code == 200
        assert response.json() == {'ok': True}

    @allure.title('Запрос без id курьера возвращает ошибку 404 Not Found')
    @allure.description('В документации указан код 400, фактически сервер возвращает 404 "Not Found."')
    def test_delete_courier_without_id_not_found(self):
        response = CourierApi.delete_without_id()

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ROUTE_NOT_FOUND

    @allure.title('Запрос с несуществующим id курьера возвращает ошибку')
    def test_delete_non_existent_courier_not_found(self):
        response = CourierApi.delete(NON_EXISTENT_ID)

        assert response.status_code == 404
        assert Messages.DELETE_COURIER_NOT_FOUND in response.json()['message']

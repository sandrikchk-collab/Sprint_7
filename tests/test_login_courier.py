import allure
import pytest

from data import Messages
from helpers import CourierApi, generate_random_string


@allure.feature('Логин курьера')
class TestLoginCourier:

    @allure.title('Курьер может авторизоваться, успешный запрос возвращает id')
    def test_login_courier_success_returns_id(self, registered_courier):
        response = CourierApi.login({
            'login': registered_courier['login'],
            'password': registered_courier['password'],
        })

        assert response.status_code == 200
        assert response.json()['id'] == registered_courier['id']

    @allure.title('Неверное поле {wrong_field} — ошибка "Учетная запись не найдена"')
    @pytest.mark.parametrize('wrong_field', ['login', 'password'])
    def test_login_with_wrong_credentials_not_found(self, registered_courier, wrong_field):
        payload = {
            'login': registered_courier['login'],
            'password': registered_courier['password'],
        }
        payload[wrong_field] = generate_random_string()
        response = CourierApi.login(payload)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.LOGIN_ACCOUNT_NOT_FOUND

    @allure.title('Пустое поле {empty_field} — ошибка "Недостаточно данных для входа"')
    @pytest.mark.parametrize('empty_field', ['login', 'password'])
    def test_login_with_empty_field_bad_request(self, registered_courier, empty_field):
        payload = {
            'login': registered_courier['login'],
            'password': registered_courier['password'],
        }
        payload[empty_field] = ''
        response = CourierApi.login(payload)

        assert response.status_code == 400
        assert response.json()['message'] == Messages.LOGIN_NOT_ENOUGH_DATA

    @allure.title('Запрос без поля login — ошибка "Недостаточно данных для входа"')
    def test_login_without_login_field_bad_request(self, registered_courier):
        response = CourierApi.login({'password': registered_courier['password']})

        assert response.status_code == 400
        assert response.json()['message'] == Messages.LOGIN_NOT_ENOUGH_DATA

    @allure.title('Авторизация под несуществующим пользователем — ошибка')
    def test_login_non_existent_courier_not_found(self):
        response = CourierApi.login({
            'login': generate_random_string(),
            'password': generate_random_string(),
        })

        assert response.status_code == 404
        assert response.json()['message'] == Messages.LOGIN_ACCOUNT_NOT_FOUND

import allure
import pytest

from data import Messages
from helpers import CourierApi


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Курьера можно создать: код 201 и ok: true')
    def test_create_courier_success(self, courier_payload):
        response = CourierApi.create(courier_payload)

        assert response.status_code == 201
        assert response.json() == {'ok': True}

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_two_identical_couriers_conflict(self, courier_payload):
        CourierApi.create(courier_payload)
        response = CourierApi.create(courier_payload)

        assert response.status_code == 409
        assert Messages.CREATE_COURIER_LOGIN_EXISTS in response.json()['message']

    @allure.title('Нельзя создать курьера с логином, который уже есть')
    def test_create_courier_with_existing_login_conflict(self, registered_courier, courier_payload):
        payload = dict(courier_payload)
        payload['password'] = 'other_password'
        payload['firstName'] = 'other_name'
        response = CourierApi.create(payload)

        assert response.status_code == 409
        assert Messages.CREATE_COURIER_LOGIN_EXISTS in response.json()['message']

    @allure.title('Без обязательного поля {missing_field} курьер не создаётся')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_without_required_field_bad_request(self, courier_payload, missing_field):
        payload = dict(courier_payload)
        payload.pop(missing_field)
        response = CourierApi.create(payload)

        assert response.status_code == 400
        assert response.json()['message'] == Messages.CREATE_COURIER_NOT_ENOUGH_DATA

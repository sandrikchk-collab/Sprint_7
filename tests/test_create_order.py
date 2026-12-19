import allure
import pytest

from data import OrderData
from helpers import OrderApi


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Заказ создаётся с цветом {color}, в ответе есть track')
    @pytest.mark.parametrize('color', OrderData.COLORS)
    def test_create_order_with_color_returns_track(self, color):
        response = OrderApi.create(color)
        track = response.json().get('track')

        assert response.status_code == 201
        assert isinstance(track, int)

        OrderApi.cancel(track)

    @allure.title('Заказ создаётся без поля color, в ответе есть track')
    def test_create_order_without_color_field_returns_track(self):
        response = OrderApi.create()
        track = response.json().get('track')

        assert response.status_code == 201
        assert isinstance(track, int)

        OrderApi.cancel(track)

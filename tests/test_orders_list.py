import allure

from helpers import OrderApi


@allure.feature('Список заказов')
class TestOrdersList:

    @allure.title('В тело ответа возвращается список заказов')
    def test_get_orders_list_returns_orders(self):
        response = OrderApi.get_list({'limit': 10})
        orders = response.json()['orders']

        assert response.status_code == 200
        assert isinstance(orders, list)
        assert len(orders) > 0
        assert 'track' in orders[0]

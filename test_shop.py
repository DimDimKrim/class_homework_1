"""
Протестируйте классы из модуля homework/models.py
"""
import pytest
from models import Product, Cart


@pytest.fixture
def product():
    return Product("book", 100, "This is a book", 1000)


class TestProducts:
    """
    Тестовый класс - это способ группировки ваших тестов по какой-то тематике
    Например, текущий класс группирует тесты на класс Product
    """

    def test_product_check_quantity(self, product):
        # TODO напишите проверки на метод check_quantity
        assert product.check_quantity(1) is True
        assert product.check_quantity(1000) is True
        assert product.check_quantity(1001) is False

    def test_product_buy(self, product):
        # TODO напишите проверки на метод buy
        product.buy(10)
        assert product.quantity == 990

    def test_product_buy_more_than_available(self, product):
        # TODO напишите проверки на метод buy,
        #  которые ожидают ошибку ValueError при попытке купить больше, чем есть в наличии
        with pytest.raises(ValueError) as error:
            product.buy(1050)
            assert 'продуктов нет' in str(error)


class TestCart:
    """
    TODO Напишите тесты на методы класса Cart
        На каждый метод у вас должен получиться отдельный тест
        На некоторые методы у вас может быть несколько тестов.
        Например, негативные тесты, ожидающие ошибку (используйте pytest.raises, чтобы проверить это)
    """

    def test_add_product(self, product):
        cart = Cart()
        cart.add_product(product, 2)
        cart.add_product(product, 3)
        assert cart.products[product] == 5

        second = Product("pen", 10, "Simple pen", 5)
        cart.add_product(second, 3)
        assert cart.products[second] == 3

    def test_remove_product_partial(self, product):
        cart = Cart()
        cart.add_product(product, 5)
        cart.remove_product(product, 2)
        assert cart.products[product] == 3

    def test_remove_product_all(self, product):
        cart = Cart()
        cart.add_product(product, 2)
        cart.remove_product(product, 2)
        assert product not in cart.products

    def test_remove_product_more_than_exist(self, product):
        cart = Cart()
        cart.add_product(product, 2)
        cart.remove_product(product, 10)
        assert product not in cart.products

    def test_clear(self, product):
        cart = Cart()
        cart.add_product(product, 5)
        cart.add_product(Product("pen", 10, "Simple pen", 2), 2)
        cart.clear()
        assert len(cart.products) == 0

    def test_get_total_price(self, product):
        cart = Cart()
        cart.add_product(product, 2)  # 100*2=200
        pen = Product("pen", 10, "Simple pen", 5)
        cart.add_product(pen, 3)      # 10*3=30
        assert cart.get_total_price() == 230

    def test_buy_success(self, product):
        pen = Product("pen", 10, "Simple pen", 5)
        cart = Cart()
        cart.add_product(product, 5)
        cart.add_product(pen, 3)
        cart.buy()
        assert product.quantity == 1000 - 5
        assert pen.quantity == 5 - 3
        assert cart.products == {}

    def test_buy_not_enough(self, product):
        pen = Product("pen", 10, "Simple pen", 5)
        cart = Cart()
        cart.add_product(product, 5)
        cart.add_product(pen, 10)  # only 5 in stock
        with pytest.raises(ValueError):
            cart.buy()
        # quantity не изменилось
        assert product.quantity == 1000
        assert pen.quantity == 5
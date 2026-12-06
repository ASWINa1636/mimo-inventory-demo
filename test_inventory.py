from inventory import update_stock
from shipping import shipping_cost


def test_stock_reduction():
    assert update_stock(100, 20) == 80


def test_no_sale():
    assert update_stock(50, 0) == 50


def test_empty_stock():
    assert update_stock(0, 0) == 0


def test_shipping_boundary():
    assert shipping_cost(1000) == 0


def test_free_shipping():
    assert shipping_cost(1500) == 0


def test_paid_shipping():
    assert shipping_cost(500) == 100

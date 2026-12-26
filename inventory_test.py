import pytest
import inventory as inv

def test_add_and_low_stock():
    stock={}
    inv.add_item(stock,"Bolt",5,10)
    assert "bolt" in inv.low_stock(stock)


def test_cannot_go_negative():
    stock = {"bolt": {"qty": 5, "reorder_level": 1}}
    with pytest.raises(ValueError):
        inv.update_qty(stock, "bolt", -6)

def test_save_and_load(tmp_path):
    path = tmp_path / "data.json"
    stock = {"nut": {"qty": 3, "reorder_level": 2}}
    inv.save(stock, path)
    assert inv.load(path) == stock


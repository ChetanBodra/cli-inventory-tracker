
import pytest
from inventory import (
    add_item,
    update_qty,
    search,
    list_items,
    low_stock,
    del_item
)
from database import get_connection


# Helper: clean test data before and after tests
@pytest.fixture(autouse=True)
def clean_test_data():

    test_items = (
        "test_bolt",
        "test_nut",
        "test_screw"
    )

    with get_connection() as conn:
        conn.execute(
            """
            DELETE FROM transactions
            WHERE item_name = ANY(%s)
            """,
            (list(test_items),)
        )

        conn.execute(
            """
            DELETE FROM items
            WHERE name = ANY(%s)
            """,
            (list(test_items),)
        )
# Helper: retrieve an item from PostgreSQL
def get_item(name):

    with get_connection() as conn:
        return conn.execute(
            """
            SELECT name, qty, reorder_level
            FROM items
            WHERE name = %s
            """,
            (name,)
        ).fetchone()


# Test 1: Add item successfully
def test_add_item():

    add_item("test_bolt", 20, 5)

    item = get_item("test_bolt")

    assert item == ("test_bolt", 20, 5)


# Test 2: Prevent duplicate item
def test_duplicate_item():

    add_item("test_bolt", 20, 5)

    with pytest.raises(ValueError):
        add_item("test_bolt", 10, 5)


# Test 3: Prevent negative quantity
def test_negative_quantity():

    with pytest.raises(ValueError):
        add_item("test_bolt", -10, 5)


# Test 4: Update stock by adding quantity
def test_add_stock():

    add_item("test_bolt", 10, 5)

    update_qty("test_bolt", 5)

    item = get_item("test_bolt")

    assert item[1] == 15


# Test 5: Update stock by removing quantity
def test_remove_stock():

    add_item("test_bolt", 10, 5)

    update_qty("test_bolt", -3)

    item = get_item("test_bolt")

    assert item[1] == 7


# Test 6: Prevent stock from becoming negative
def test_prevent_negative_stock():

    add_item("test_bolt", 5, 2)

    with pytest.raises(ValueError):
        update_qty("test_bolt", -10)

    item = get_item("test_bolt")

    assert item[1] == 5


# Test 7: Search item
def test_search_item():

    add_item("test_bolt", 10, 5)

    result = search("test_bolt")

    assert result is not None


# Test 8: Identify low-stock items
def test_low_stock():

    add_item("test_bolt", 3, 5)

    result = low_stock()

    assert ("test_bolt", 3, 5) in result


# Test 9: Delete item
def test_delete_item():

    add_item("test_bolt", 10, 5)

    del_item("test_bolt")

    assert get_item("test_bolt") is None


# Test 10: Transaction history
def test_transaction_history():

    add_item("test_bolt", 10, 5)

    update_qty("test_bolt", 5)

    with get_connection() as conn:
        history = conn.execute(
            """
            SELECT transaction_type, quantity_change,
                   previous_qty, new_qty
            FROM transactions
            WHERE item_name = %s
            ORDER BY transaction_id
            """,
            ("test_bolt",)
        ).fetchall()

    assert len(history) == 2
    assert history[0] == ("ADD", 10, 0, 10)
    assert history[1] == ("ADD", 5, 10, 15)

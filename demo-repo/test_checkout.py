from checkout import checkout


def test_discount_is_applied_before_tax():
    assert checkout(100, 10, 10) == 99


def test_no_discount():
    assert checkout(100, 0, 10) == 110


def test_full_discount():
    assert checkout(50, 50, 10) == 0

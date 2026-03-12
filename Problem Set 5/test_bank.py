from bank import value

def test_hello():
    assert value("hello") == 0
def test_h():
    assert value("how") == 20
def test_nothello():
    assert value("what") == 100
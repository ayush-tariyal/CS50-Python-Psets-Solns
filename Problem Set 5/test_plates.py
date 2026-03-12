from plates import is_valid

def test_len():
    assert is_valid("HELLOS") == True
def test_start_with_2_letters():
    assert is_valid("GOODBYE") == False
def test_last_num():
    assert is_valid("CSI250") == True
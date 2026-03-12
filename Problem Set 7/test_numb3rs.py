from numb3rs import validate
import pytest

def test_alphabet():
    validate("cat.dog.bear")
def test_leading_zeroes():
    validate("002.112.233.3")
def test_length():
    validate("22.233.150.33.212")
def test_alphanumeric():
    validate("cat.dog.12.34")
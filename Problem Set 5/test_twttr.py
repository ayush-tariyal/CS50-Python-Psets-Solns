from twttr import shorten

def test_amazon():
    assert shorten("Amazon") == "mzn"
    
def test_twitter():
    assert shorten("Twitter") == "Twttr"
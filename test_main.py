from main import tambah


def test_tambah():
    assert tambah(1, 2) == 3


def test_tambah_benar():
    assert tambah(2, 3) == 5

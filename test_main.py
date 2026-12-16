from main import tambah


def test_tambah():
    assert tambah(1, 2) == 3


def test_tambah_gagal():
    assert tambah(1, 2) == 4

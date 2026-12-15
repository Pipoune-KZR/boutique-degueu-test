from utils import calcul_prix


def test_client_normal_sans_code():
    assert calcul_prix(10, 2, "normal", "", "FR", False, None) == 24.0


def test_client_normal_promo10():
    assert calcul_prix(10, 2, "normal", "PROMO10", "FR", False, None) == 21.6


def test_client_vip():
    assert calcul_prix(10, 2, "vip", "", "FR", False, None) == 21.6

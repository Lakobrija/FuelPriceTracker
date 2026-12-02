from changes import find_changes

def make_old(b95="1,50 EUR"):
    return {
        ("Hrvaška", "b95"): b95,
        ("Hrvaška", "b98"): None,
        ("Hrvaška", "diesel"): "1,40 EUR",
        ("Avstrija", "b95"): "1,60 EUR",
        ("Avstrija", "b98"): None,
        ("Avstrija", "diesel"): "1,50 EUR",
    }


def make_new(hr_b95="1,50 EUR", at_b95="1,60 EUR"):
    return {
        "Hrvaška": {"b95": hr_b95, "b98": None, "diesel": "1,40 EUR"},
        "Avstrija": {"b95": at_b95, "b98": None, "diesel": "1,50 EUR"},
    }


def test_no_changes():
    assert find_changes(make_old(), make_new()) == []


def test_detects_change():
    changes = find_changes(make_old(), make_new(hr_b95="1,49 EUR"))
    assert changes == [("Hrvaška", "b95", "1,50 EUR", "1,49 EUR")]


def test_first_run_with_empty_old_returns_nothing():
    assert find_changes({}, make_new()) == []


def test_country_filter():
    new = make_new(hr_b95="1,49 EUR", at_b95="1,70 EUR")
    changes = find_changes(make_old(), new, countries=["Avstrija"])
    assert changes == [("Avstrija", "b95", "1,60 EUR", "1,70 EUR")]


def test_fuel_filter():
    new = make_new(hr_b95="1,49 EUR")
    assert find_changes(make_old(), new, fuels=("diesel",)) == []

def test_price_disappears():
    changes = find_changes(make_old(), make_new(hr_b95=None))
    assert changes == [("Hrvaška", "b95", "1,50 EUR", None)]

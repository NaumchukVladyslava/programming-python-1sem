import pytest

from expenses import load_expenses, parse_line, total_by_category

#Task 2: assert
def test_parse_line_valid():
    record = parse_line("2026-09-21;food;85.50;lunch")
    assert record["category"] == "food"
    assert record["amount"] == 85.5


def test_parse_line_returns_dict_with_all_fields():
    record = parse_line("2026-09-21;food;85.50;lunch")
    assert record == {"date": "2026-09-21", "category": "food",
                      "amount": 85.5, "comment": "lunch"}


def test_parse_line_amount_is_float():
    record = parse_line("2026-09-22;transport;40;bus")
    assert isinstance(record["amount"], float)
    assert record["amount"] == 40.0


# Task 3: вийнятки
def test_parse_line_bad_amount():
    with pytest.raises(ValueError):
        parse_line("2026-09-21;food;abc;lunch")


def test_parse_line_too_few_fields():
    with pytest.raises(ValueError):
        parse_line("2026-09-21;food;85.50")


def test_parse_line_too_many_fields():
    with pytest.raises(ValueError):
        parse_line("2026-09-21;food;85.50;lunch;extra")


# Task 4: параметризація
@pytest.mark.parametrize("line, category, amount", [
    ("2026-09-28;shopping;6245.00;online store order", "shopping", 6245.0),
    ("2026-09-28;food;1093.00;semi-finished food", "food", 1093.0),
    ("2026-09-30;sweets;650.00;Cake lovely bento cake", "sweets", 650.0),
    ("2026-10-01;transport;100.00;JET.UA scooter rental", "transport", 100.0),
    ("2026-10-05;coffee;256.00;GoodMorning coffee", "coffee", 256.0),
])
def test_parse_line_param(line, category, amount):
    record = parse_line(line)
    assert record["category"] == category
    assert record["amount"] == amount

# Task 5: tmp_path

def test_total_by_category(tmp_path):
    path = tmp_path / "expenses.csv"
    path.write_text(
        "# date;category;amount;comment\n"
        "2026-09-21;food;85.50;lunch\n"
        "\n"
        "2026-09-22;food;14.50;coffee\n",
        encoding="utf-8",
    )
    totals = total_by_category(load_expenses(path))
    assert totals == {"food": 100.0}


def test_total_by_category_real_file():
    totals = total_by_category(load_expenses("data/expenses.csv"))
    assert totals == {
        "shopping": 6245.0,
        "food": 2686.0,
        "sweets": 650.0,
        "transport": 190.0,
        "household": 399.0,
        "coffee": 256.0,
        "rent": 3500.0,
    }
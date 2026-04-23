import pytest
from fastapi import HTTPException

from app.services.csv_service import parse_and_validate_csv, total_profit


def test_valid_csv_input():
    content = b"buy_price,sell_price,quantity,symbol\n10,15,2,AAPL\n20,19,1,MSFT\n"
    dataframe = parse_and_validate_csv(content)
    assert len(dataframe) == 2
    assert total_profit(dataframe) == pytest.approx(9.0)


def test_missing_required_columns():
    content = b"buy_price,sell_price\n10,15\n"
    with pytest.raises(HTTPException) as exc:
        parse_and_validate_csv(content)
    assert exc.value.status_code == 400
    assert "Missing required columns" in exc.value.detail


def test_invalid_data_types():
    content = b"buy_price,sell_price,quantity\nabc,15,2\n"
    with pytest.raises(HTTPException) as exc:
        parse_and_validate_csv(content)
    assert exc.value.status_code == 400
    assert "must be numeric" in exc.value.detail


def test_empty_file():
    with pytest.raises(HTTPException) as exc:
        parse_and_validate_csv(b"")
    assert exc.value.status_code == 400
    assert "empty" in exc.value.detail.lower()

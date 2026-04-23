from io import StringIO

import pandas as pd
from fastapi import HTTPException

REQUIRED_COLUMNS = {"buy_price", "sell_price", "quantity"}


def parse_and_validate_csv(file_bytes: bytes) -> pd.DataFrame:
    if not file_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    try:
        content = file_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise HTTPException(status_code=400, detail="CSV must be UTF-8 encoded.") from exc

    if not content.strip():
        raise HTTPException(status_code=400, detail="CSV content is empty.")

    try:
        dataframe = pd.read_csv(StringIO(content))
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Invalid CSV format.") from exc

    if dataframe.empty:
        raise HTTPException(status_code=400, detail="CSV has no data rows.")

    missing = REQUIRED_COLUMNS.difference(dataframe.columns)
    if missing:
        raise HTTPException(
            status_code=400,
            detail=f"Missing required columns: {', '.join(sorted(missing))}.",
        )

    numeric_cols = ["buy_price", "sell_price", "quantity"]
    for col in numeric_cols:
        dataframe[col] = pd.to_numeric(dataframe[col], errors="coerce")

    if dataframe[numeric_cols].isnull().any().any():
        raise HTTPException(
            status_code=400,
            detail="Columns buy_price, sell_price, and quantity must be numeric.",
        )

    if "symbol" not in dataframe.columns:
        dataframe["symbol"] = "UNKNOWN"
    if "trade_date" not in dataframe.columns:
        dataframe["trade_date"] = pd.Timestamp.now("UTC").date()

    dataframe["profit_loss"] = (dataframe["sell_price"] - dataframe["buy_price"]) * dataframe["quantity"]
    return dataframe


def total_profit(dataframe: pd.DataFrame) -> float:
    return float(dataframe["profit_loss"].sum())

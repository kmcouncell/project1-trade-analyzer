from datetime import date

from pydantic import BaseModel, EmailStr, Field


class UploadMetadata(BaseModel):
    user_email: EmailStr
    user_name: str = Field(min_length=1, max_length=120)


class UploadResponse(BaseModel):
    total_profit: float
    rows_processed: int


class AnalysisRequest(BaseModel):
    user_email: EmailStr


class AnalysisResponse(BaseModel):
    risk_analysis: str
    suggestions: list[str]


class TradeCreate(BaseModel):
    symbol: str = "UNKNOWN"
    buy_price: float
    sell_price: float
    quantity: float
    profit_loss: float
    trade_date: date

from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.trade import Trade
from app.models.user import User


def get_or_create_user(db: Session, email: str, name: str) -> User:
    user = db.scalar(select(User).where(User.email == email))
    if user:
        if user.name != name:
            user.name = name
            db.add(user)
            db.commit()
            db.refresh(user)
        return user

    user = User(email=email, name=name)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def save_trades(db: Session, user_id: int, rows: list[dict]) -> None:
    trades = []
    for row in rows:
        trades.append(
            Trade(
                user_id=user_id,
                symbol=str(row.get("symbol", "UNKNOWN")),
                buy_price=float(row["buy_price"]),
                sell_price=float(row["sell_price"]),
                quantity=float(row["quantity"]),
                profit_loss=float(row["profit_loss"]),
                trade_date=_safe_trade_date(row.get("trade_date")),
            )
        )
    db.add_all(trades)
    db.commit()


def summarize_user_portfolio(db: Session, user_email: str) -> dict:
    user = db.scalar(select(User).where(User.email == user_email))
    if not user:
        return {"trade_count": 0, "total_profit": 0.0, "avg_profit": 0.0}

    user_trades = db.scalars(select(Trade).where(Trade.user_id == user.id)).all()
    if not user_trades:
        return {"trade_count": 0, "total_profit": 0.0, "avg_profit": 0.0}

    profits = [trade.profit_loss for trade in user_trades]
    return {
        "trade_count": len(profits),
        "total_profit": float(sum(profits)),
        "avg_profit": float(sum(profits) / len(profits)),
    }


def performance_over_time(db: Session, user_email: str) -> list[dict]:
    user = db.scalar(select(User).where(User.email == user_email))
    if not user:
        return []

    trades = db.scalars(select(Trade).where(Trade.user_id == user.id).order_by(Trade.trade_date)).all()
    return [
        {"date": trade.trade_date.isoformat(), "profit_loss": trade.profit_loss}
        for trade in trades
    ]


def _safe_trade_date(value) -> date:
    if isinstance(value, date):
        return value
    return date.today()

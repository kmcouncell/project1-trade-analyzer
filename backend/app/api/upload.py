import logging

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas import UploadResponse
from app.services.csv_service import parse_and_validate_csv, total_profit
from app.services.portfolio_service import get_or_create_user, save_trades

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/upload", tags=["upload"])


@router.post("", response_model=UploadResponse)
async def upload_csv(
    file: UploadFile = File(...),
    user_email: str = Form(...),
    user_name: str = Form(...),
    db: Session = Depends(get_db),
):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed.")

    file_bytes = await file.read()
    dataframe = parse_and_validate_csv(file_bytes)

    user = get_or_create_user(db=db, email=user_email, name=user_name)
    save_trades(db=db, user_id=user.id, rows=dataframe.to_dict(orient="records"))

    profit = total_profit(dataframe)
    logger.info("Processed CSV for %s with %s rows", user_email, len(dataframe))
    return UploadResponse(total_profit=profit, rows_processed=len(dataframe))

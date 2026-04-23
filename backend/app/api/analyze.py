from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas import AnalysisRequest, AnalysisResponse
from app.services.analysis_service import generate_risk_analysis
from app.services.portfolio_service import performance_over_time, summarize_user_portfolio

router = APIRouter(prefix="/analyze", tags=["analyze"])


@router.post("", response_model=AnalysisResponse)
async def analyze_portfolio(payload: AnalysisRequest, db: Session = Depends(get_db)):
    summary = summarize_user_portfolio(db=db, user_email=payload.user_email)
    model_response = await generate_risk_analysis(summary)
    return AnalysisResponse(
        risk_analysis=model_response["risk_analysis"],
        suggestions=model_response["suggestions"],
    )


@router.get("/performance")
def get_performance(user_email: str, db: Session = Depends(get_db)):
    return {"data": performance_over_time(db=db, user_email=user_email)}

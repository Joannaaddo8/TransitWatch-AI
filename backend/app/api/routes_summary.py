from fastapi import APIRouter
from app.services.analytics_engine import analyze_transit_data
from app.services.summary_engine import generate_operational_summary

router = APIRouter()


@router.get("/summary")
def get_operational_summary():
    analysis = analyze_transit_data()
    summary = generate_operational_summary(analysis)

    return {
        "status": "success",
        "data": summary
    }


# Old path, kept so a frontend deployed before this change keeps working.
# Hidden from the API docs. Safe to remove once the frontend uses /summary.
@router.get("/crew-ai/summary", include_in_schema=False, deprecated=True)
def get_operational_summary_legacy():
    return get_operational_summary()

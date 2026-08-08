from fastapi import APIRouter

from .models import SearchRequest
from .scraper import search_google_maps
from .csv_exporter import save_leads_to_csv


router = APIRouter()


@router.post("/search")
def search(request: SearchRequest):

    print("\n" + "=" * 60)
    print("Search request received")
    print(f"Category: {request.category}")
    print(f"Latitude: {request.latitude}")
    print(f"Longitude: {request.longitude}")
    print(f"Radius: {request.radius}")

    leads = search_google_maps(
        category=request.category,
        latitude=request.latitude,
        longitude=request.longitude,
        radius=request.radius,
        max_scrolls=20,
        max_results=100,
    )

    csv_path = save_leads_to_csv(
        leads,
        filename="leads.csv",
    )

    return {
        "success": True,
        "count": len(leads),
        "csv_path": csv_path,
        "leads": leads,
    }
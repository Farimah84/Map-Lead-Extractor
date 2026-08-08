from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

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
        "download_url": "/download",
        "leads": leads,
    }


@router.get("/download")
def download_csv():

    csv_path = Path("output/leads.csv")

    if not csv_path.exists():

        raise HTTPException(
            status_code=404,
            detail="CSV file not found.",
        )

    return FileResponse(
        path=csv_path,
        media_type="text/csv",
        filename="leads.csv",
    )
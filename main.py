from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

app = FastAPI(
    title="PawPal Review Service",
    description="Microservice for managing reviews and ratings in PawPal dog-walking coordination system.",
)


class ReviewCreate(BaseModel):
    walkId: str
    ownerId: str
    walkerId: str
    rating: float = Field(..., ge=1.0, le=5.0)
    comment: Optional[str] = None


class ReviewUpdate(BaseModel):
    rating: Optional[float] = Field(None, ge=1.0, le=5.0)
    comment: Optional[str] = None


class Review(BaseModel):
    id: str
    walkId: str
    ownerId: str
    walkerId: str
    rating: float = Field(..., ge=1.0, le=5.0)
    comment: Optional[str] = None
    createdAt: datetime
    updatedAt: datetime


# Endpoints
@app.get("/")
async def root():
    return {"service": "PawPal Review Service"}


@app.get("/reviews", response_model=List[Review])
async def list_reviews(
    walkerId: Optional[str] = None,
    ownerId: Optional[str] = None,
):
    """
    List all reviews

    Filter reviews by walker ID or owner ID if provided.
    """
    raise HTTPException(status_code=501, detail="Not implemented")


@app.post("/reviews", response_model=Review, status_code=201)
async def create_review(review: ReviewCreate):
    """
    Create a new review

    Creates a review for a completed walk with rating and optional comment.
    """
    raise HTTPException(status_code=501, detail="Not implemented")


@app.get("/reviews/{reviewId}", response_model=Review)
async def get_review(reviewId: str):
    """
    Get a review by ID

    Returns the review details for the specified review ID.
    """
    raise HTTPException(status_code=501, detail="Not implemented")


@app.patch("/reviews/{reviewId}", response_model=Review)
async def update_review(
    reviewId: str,
    review_update: ReviewUpdate = None,
):
    """
    Update an existing review

    Updates the rating and/or comment for an existing review.
    """
    raise HTTPException(status_code=501, detail="Not implemented")


@app.delete("/reviews/{reviewId}", status_code=204)
async def delete_review(reviewId: str):
    """
    Delete a review

    Permanently removes a review from the system.
    """
    raise HTTPException(status_code=501, detail="Not implemented")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8001)

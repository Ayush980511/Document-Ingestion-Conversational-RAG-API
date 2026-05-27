from fastapi import APIRouter

from pydantic import BaseModel

from app.db.database import SessionLocal

from app.models.booking import Booking


router = APIRouter()


class BookingRequest(BaseModel):

    name: str

    email: str

    date: str

    time: str


@router.post("/book-interview")
async def book_interview(
    request: BookingRequest
) -> dict:

    db = SessionLocal()

    booking = Booking(
        name=request.name,
        email=request.email,
        date=request.date,
        time=request.time
    )

    db.add(booking)

    db.commit()

    db.refresh(booking)

    db.close()

    return {
        "message": "Interview booked successfully",
        "booking_id": booking.id
    }
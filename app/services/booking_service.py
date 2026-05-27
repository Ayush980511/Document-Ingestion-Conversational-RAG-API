import re

from sqlalchemy.orm import Session

from app.models.booking import Booking


class BookingService:

    def extract_booking_details(
        self,
        text: str
    ) -> dict:

        name_match = re.search(
            r"name is ([A-Za-z ]+)",
            text,
            re.IGNORECASE
        )

        email_match = re.search(
            r'[\w\.-]+@[\w\.-]+',
            text
        )

        date_match = re.search(
            r'\d{4}-\d{2}-\d{2}',
            text
        )

        time_match = re.search(
            r'\d{1,2}:\d{2}',
            text
        )

        return {
            "name": (
                name_match.group(1)
                if name_match else None
            ),
            "email": (
                email_match.group(0)
                if email_match else None
            ),
            "date": (
                date_match.group(0)
                if date_match else None
            ),
            "time": (
                time_match.group(0)
                if time_match else None
            )
        }

    def create_booking(
        self,
        db: Session,
        details: dict
    ) -> Booking:

        booking = Booking(
            name=details["name"],
            email=details["email"],
            date=details["date"],
            time=details["time"]
        )

        db.add(booking)

        db.commit()

        db.refresh(booking)

        return booking
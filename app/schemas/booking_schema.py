from pydantic import BaseModel


class BookingRequest(BaseModel):

    session_id: str

    message: str


class BookingResponse(BaseModel):

    response: str
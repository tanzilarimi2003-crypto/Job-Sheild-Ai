
from pydantic import BaseModel
from datetime import datetime


class HistoryResponse(BaseModel):

    id: int

    activity_type: str

    input_data: str | None = None

    result_data: str | None = None

    created_at: datetime

    class Config:
        from_attributes = True

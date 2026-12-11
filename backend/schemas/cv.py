
from pydantic import BaseModel
from datetime import datetime


class CVResponse(BaseModel):

    id: int

    file_name: str

    file_path: str | None = None

    is_primary: bool

    created_at: datetime

    class Config:
        from_attributes = True

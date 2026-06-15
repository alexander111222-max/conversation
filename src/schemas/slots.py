from datetime import time

from pydantic import BaseModel, ConfigDict


class SlotAddRequestSchema(BaseModel):
    time_start: time
    time_end: time


class SlotAddSchema(SlotAddRequestSchema):
    pass


class SlotSchema(BaseModel):
    id: int
    time_start: time
    time_end: time

    model_config = ConfigDict(from_attributes=True)
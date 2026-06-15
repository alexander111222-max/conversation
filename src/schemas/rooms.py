from pydantic import BaseModel, ConfigDict


class RoomAddRequestSchema(BaseModel):
    title: str
    price: int | None = None
    capacity: int


class RoomAddSchema(RoomAddRequestSchema):
    pass


class RoomPatchRequestSchema(BaseModel):
    title: str | None = None
    price: int | None = None
    capacity: int | None = None


class RoomSchema(BaseModel):
    id: int
    title: str
    price: int | None = None
    capacity: int

    model_config = ConfigDict(from_attributes=True)
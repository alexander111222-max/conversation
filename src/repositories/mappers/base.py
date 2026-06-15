from typing import TypeVar

from pydantic import BaseModel
from pydantic.v1.schema import schema

from src.database import Base

SchemaType = TypeVar("SchemaType", bound=BaseModel)


class DataMapper:
    schema: SchemaType
    model: Base
    @classmethod
    def map_to_domain_entity(cls, data):
        return cls.schema.model_validate(data)

    @classmethod
    def map_to_persistence_entity(cls, data):
        return cls.model(**data.model_dump())



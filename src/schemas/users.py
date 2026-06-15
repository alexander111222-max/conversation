from pydantic import BaseModel, Field, EmailStr, ConfigDict

from src.models.users import Role


class UserSchema(BaseModel):
    id: int
    name: str
    surname: str
    age: int
    phone: str
    email: EmailStr
    role: Role

    model_config = ConfigDict(from_attributes=True)


class UserWithHashedPasswordSchema(UserSchema):
    hashed_password: str


class UserAddRequestSchema(BaseModel):
    name: str
    surname: str
    age: int = Field(ge=18, le=120)
    phone: str
    email: EmailStr
    password: str


class UserAddSchema(BaseModel):
    name: str
    surname: str
    age: int = Field(ge=18, le=120)
    phone: str
    email: EmailStr
    hashed_password: str
    role: Role


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


class UserPatchSchema(BaseModel):
    name: str | None = None
    surname: str | None = None
    age: int | None = None
    phone: str | None = None
    email: EmailStr | None = None
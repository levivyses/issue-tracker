from pydantic import BaseModel, constr, Field
from typing import Optional
import datetime

class UserCreate(BaseModel):
    username: constr(min_length=3, max_length=50)
    password: constr(min_length=6)

class UserOut(BaseModel):
    id: int
    username: str
    is_active: bool
    is_admin: bool
    created_at: datetime.datetime

    class Config:
        orm_mode = True

class IssueBase(BaseModel):
    title: constr(min_length=1, max_length=200)
    description: Optional[str] = ""
    priority: int = Field(default=3, ge=1, le=5)

class IssueCreate(IssueBase):
    pass

class IssueUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[str]
    priority: Optional[int]

class IssueOut(IssueBase):
    id: int
    status: str
    owner_id: Optional[int]
    created_at: datetime.datetime

    class Config:
        orm_mode = True

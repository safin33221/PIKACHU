from typing import Any

from pydantic import BaseModel, Field


class CommandRequest(BaseModel):
    command: str = Field(..., min_length=1)


class DashboardEvent(BaseModel):
    type: str
    payload: dict[str, Any] = Field(default_factory=dict)


class DashboardMessage(BaseModel):
    type: str
    data: dict[str, Any] = Field(default_factory=dict)

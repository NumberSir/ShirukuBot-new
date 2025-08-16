from pydantic import BaseModel, Field


class Config(BaseModel, extra="allow"):
    paratranz_token: str = Field(default="")


__all__ = [
    "Config"
]
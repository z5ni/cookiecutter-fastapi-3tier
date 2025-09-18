# Add your data models here
# Example:
#
# from dataclasses import dataclass
# from typing import Optional
# from pydantic import BaseModel, ConfigDict
#
#
# # Pydantic models for API serialization/validation
# class YourResourceBase(BaseModel):
#     """Base model with common fields"""
#     name: str
#
#
# class YourResourceCreate(YourResourceBase):
#     """Model for creating a new resource"""
#     pass
#
#
# class YourResourceUpdate(BaseModel):
#     """Model for updating a resource"""
#     name: Optional[str] = None
#
#
# class YourResource(YourResourceBase):
#     """Complete resource model"""
#     id: int
#
#     model_config = ConfigDict(from_attributes=True)
#
#
# # Dataclass models for internal use
# @dataclass
# class YourResourceData:
#     """Internal dataclass representation"""
#     id: int
#     name: str
#
#     def to_dict(self) -> dict:
#         """Convert to dictionary"""
#         return {"id": self.id, "name": self.name}
#
#     @classmethod
#     def from_dict(cls, data: dict) -> "YourResourceData":
#         """Create from dictionary"""
#         return cls(id=data["id"], name=data["name"])

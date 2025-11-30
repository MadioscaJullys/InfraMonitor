from pydantic import BaseModel


class BaseSchema(BaseModel):
    """Base Pydantic schema for the project.

    Centralizes Pydantic v2 model configuration so individual schemas don't need to
    repeat `model_config = {"from_attributes": True}`.
    """

    model_config = {"from_attributes": True, "populate_by_name": True}

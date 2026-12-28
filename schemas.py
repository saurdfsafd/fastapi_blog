from pydantic import BaseModel, Field, ConfigDict

class PostBase(BaseModel):
    title:str = Field(min_length=1, max_length=100)
    content:str = Field(min_length=1)
    author:str = Field(min_length=1, max_length=100)

class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    model_config = ConfigDict(from_attributes=True) # Read data from attributes not just dict

    id: int
    date_posted: str

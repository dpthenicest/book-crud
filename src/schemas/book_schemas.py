from pydantic import BaseModel, ConfigDict, Field

class BookCreate(BaseModel):
  title:str = Field(min_length=1, max_length=50)
  author_id:int = Field(gt=0)

class BookResponse(BaseModel):
  model_config = ConfigDict(from_attributes=True)
  id: int
  title: str
  author_id: int
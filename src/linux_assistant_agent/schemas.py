from pydantic import BaseModel,Field


class GenerateRequest(BaseModel):
    request: str = Field(min_length=1,max_length=2000)

class ModelResponse(BaseModel):
    response : str
    commands : list[str]
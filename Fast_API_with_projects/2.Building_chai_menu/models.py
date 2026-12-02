# pydantic models are written to maintain the data format and input output data validation.

from pydantic import BaseModel

# class for input data validation

class MenuItem(BaseModel):

    id:int
    name:str
    category:str
    price:float
    description: str 
    available:bool 

# pydantic model for output data 

class MenuResponse(BaseModel):
    status: str ="success"
    count: int
    items:list[MenuItem]
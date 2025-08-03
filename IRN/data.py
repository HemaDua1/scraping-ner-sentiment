from pydantic import BaseModel, Field

class Data(BaseModel):
    First_Name: str = Field(..., description="First Name of the entity")
    Last_Name: str = Field(..., description="Last Name of the entity")
    Age: int = Field(..., description="Age of the entity")
    Nationality: str = Field(..., description="Nationality of the entity")
    Gender: str = Field(..., description="Gender of the entity")
    Height: str = Field(..., description="Height of the entity")
    Weight: str = Field(..., description="Weight of the entity")
    Charges: str = Field(..., description="Charges against the entity")
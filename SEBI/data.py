from pydantic import BaseModel, Field
from typing import List
class Data(BaseModel):
    Name:List[str]=Field(...,description="Name of the entity")
    PAN:List[str]=Field(...,description="PAN number")
    CIN:List[str]=Field(...,description="CIN number")
    Organization:str=Field(...,description="Organization name")
    Address:str=Field(...,description="Address")
    Sentiment:dict[str,str]=Field(...,description="Sentiment")
    Source_pdf_url:str=Field(...,description="Source PDF URL")
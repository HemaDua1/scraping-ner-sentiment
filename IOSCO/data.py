from pydantic import BaseModel,Field

class Data(BaseModel):
    Commercial_Name: str = Field(...,description="Commercial Name")
    Corporate_Name: str=Field(...,description="Corporate Name ")
    URL: str = Field(...,description="URL")
    Regulator: str = Field(...,description="The authority that issued the warning.")
    Date: str = Field(...,description="Date of publication")
    Warning_ID: str =Field(...,description="Warning ID")
    NCA : str=Field(...,description="National Competent Authority")
    DPNCA : str=Field(...,description="Date Published At NCA")
    DPIOSCO: str=Field(...,description="Date Published At IOSCO")
    Last_Updated:str=Field(...,description="Date of Last Updated")
    NCA_URL:str=Field(...,description="National Competent Authority URL")
    Other_URL:str=Field(...,description="Other URL")
    Category:str=Field(...,description="Category")
    Additional_Information:str=Field(...,description="Additional Information")
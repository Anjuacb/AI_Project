from pydantic import BaseModel,Field, ConfigDict

class BankingSummary(BaseModel):
    #ConfigDict is a special dictionary used to customize how a model behaves during validation and serialization.
    #extra="forbid" rejects unexpected fields.
     model_config=ConfigDict(extra="forbid")
     customer_id:str
     annual_income:float =Field(gt=0)
     outstanding_loan:float =Field(ge=0)
     debt_to_income_ratio:float = Field(ge=0)
     summary:str =Field(min_length=1)
     missing_information:list[str] = Field(
         #default_factory=list creates a separate empty list for each object.
         default_factory=list
     )



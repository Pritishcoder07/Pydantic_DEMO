
# Define a Pydantic model with field validation
# field Validator is used to validate the Email field to ensure it ends with '@gmail.com' 
# or to check particular conditions for the field values.

from pydantic import BaseModel , field_validator , EmailStr
from typing import List , Optional 


class Patient(BaseModel):
    name : str
    age : int 
    gender : str
    Email : EmailStr
    married : bool
    medical_history : List[str]
    allergies : Optional[List[str]] 

    @field_validator('Email')
    @classmethod
  # It is also the way to do  
   # def email_validator(cls, value):
    #    if not value.endswith('@gmail.com'):
     #       raise ValueError("Email must be a Gmail address")
      #  return value
    def email_validator(cls, value):

       valid_domain = ['hdfc.com','icic.com']
       domain_name = value.split('@')[-1]

       if domain_name not in valid_domain:
           raise ValueError(f"Email must be one of the following domains: {', '.join(valid_domain)}") 

def Insert_Patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.gender)
    print(patient.Email)
    print(patient.married)
    print(patient.medical_history)
    print(patient.allergies)
    print("Patient inserted successfully")

patient_info = {'name':"Apple",'age':25,'gender':'Female','Email':'apple@hdfc.com','married':False,'medical_history':['Diabetes'],'allergies':['Dust']}

patient1=Patient(**patient_info)

Insert_Patient(patient1)
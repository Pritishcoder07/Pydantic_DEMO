
# field Validator -  is used to validate the Email field to ensure it ends with '@gmail.com' -----------
# ------ or to check particular conditions for the field values.
# Type Conversion - Pydantic automatically converts types when possible,-------
# ------ such as converting a string to an integer if the field is defined as an int.


# Define a Pydantic model with field validation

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

# Type conversion is always present in pydantic not need to use mode ='before' for type conversion but if you want to use it then you can use it. 
    @field_validator('age',mode ='after')
    @classmethod   
    def age_validator(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError("More than 100 years old is not allowed")
        

    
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
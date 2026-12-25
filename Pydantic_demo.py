# Basic Pydantic Example
# Type Validation
# Define a pydantic model

from pydantic import BaseModel

class Patient(BaseModel):
    name : str
    age : int 

# Function to insert a patient

def Insert_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("Patient inserted successfully")

def Update_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("Patient updated successfully")


patient_info = {'name':"Apple",'age':25}  

patient1=Patient(**patient_info)

Insert_patient(patient1)    
Update_patient(patient1)
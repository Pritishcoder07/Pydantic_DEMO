# Computed Fields in Pydantic
#  which calculates a value from other fields and includes it when saving or exporting data, rather than running extra validation on it.


from pydantic import BaseModel , EmailStr, computed_field
from typing import List , Optional 



class Patient(BaseModel):
    name : str
    age : int 
    gender : str
    Email : EmailStr
    weight : float
    height : float
    married : bool
    medical_history : List[str]
    allergies : Optional[List[str]] 


    @computed_field
    @property
    def Bmi(self) -> float:
        return self.weight / (self.height ** 2)




def Insert_Patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.gender)
    print(patient.Email)
    print(patient.married)
    print(patient.weight)
    print(patient.height)
    print(patient.Bmi)
    print(patient.medical_history)
    print(patient.allergies)
    print("Patient inserted successfully")

patient_info = {'name':"Apple",'age':25,'gender':'Female','weight':70.5,'height':175.0,'Email':'apple@hdfc.com','married':False,'medical_history':['Diabetes'],'allergies':['Dust']}

patient1=Patient(**patient_info)

Insert_Patient(patient1)
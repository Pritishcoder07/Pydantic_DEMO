#nested Validator -- 
# Nested Models in Pydantic are models in which one Pydantic model is used as a field inside another Pydantic model

from pydantic import BaseModel

class Address(BaseModel):
    street : str
    city : str
    state : str
    

class Patient(BaseModel):
    name : str
    age : int 
    gender : str
    address : Address
                
address_dict = {'street':'Civil line','city':'Manendhraghar','state':'Chhattisgarh'}

address1 = Address(**address_dict)

patient_dict = {'name':"Apple",'age':25,'gender':'Male','address':address1}

patient1 = Patient(**patient_dict)


print(patient1.name)
print(patient1.age) 
print(patient1.gender)
print(patient1.address)
print(patient1.address.street)


temp = patient1.model_dump(include={'name','age'})
print(temp) 
print(type(temp))

#temp = patient1.model_dump(exlude_unset = True)
# --> it not take that is not set like defalut value it only work on the protper data which is set by user

temp1 = patient1.model_dump_json(exclude={'address'})
print(temp1)
print(type(temp1))
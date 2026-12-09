from datetime import date
from uuid import UUID 
from pydantic import BaseModel, ValidationError, SecretStr, Field

# importing data
class Student(BaseModel):
    id: UUID
    name: str 
    dob: date
    gpa: float


# input as a dict
raw_dict = {
    "id": "61df4e0e-1392-49cf-8c45-ee7b0e9176c0",
    "name": "Ram",
    "dob": "2000-10-12",
    "gpa": 3.8
}

print(type(raw_dict))
print(Student(**raw_dict))
s1 = Student.model_validate(raw_dict)
print(s1)
print(type(s1))
print(type(s1.gpa))

print(' ~ '*20)
# input as json
raw_data = '{"id": "61df4e0e-1392-49cf-8c45-ee7b0e9176c0","name": "Ram","dob": "2000-10-12","gpa": "3.8"}'

print(type(raw_data))


# Exporting data from LLM
s2 = Student.model_validate_json(raw_data)
print(s2)
print(type(s2))
print(type(s2.id))

print(' ~ '*20)
#      Method	                  Input	                    Output
# model_validate()	        Python dictionary	        Pydantic object
# model_validate_json()	    JSON string/bytes	        Pydantic object
# model_validate_strings()	Dictionary of strings	    Pydantic object
# model_dump()	            Pydantic object	            Python dictionary

py_dict = s1.model_dump()       # python json format
print(py_dict)
print(type(py_dict))
print(py_dict["dob"])
print(type(py_dict["dob"]))

print(' ~~ '*20)

json_safe_dict = s1.model_dump(mode='json')     # python json format
print(json_safe_dict)
print(type(json_safe_dict))
print(json_safe_dict["dob"])        # everything in json format is string
print(type(json_safe_dict["dob"]))

print(' ~~ '*20)

json_text = s1.model_dump_json()        # normal json format
print(json_text)

print(' ~~ '*20)

json_text = s1.model_dump_json(indent=4)        # normal json format
print(json_text)

print('-'*20)

# Filtering Exports

class UserProfile(BaseModel):
    username: str
    email: str
    role: str = 'Student'
    bio: str | None = None
    phone: str | None = None

u = UserProfile(username='ramanshu', email='ramanshu@gmail.com')
print(u)

print(u.model_dump(include={"username", "role"}))
print(u.model_dump(exclude={"email"}))
print(u.model_dump(exclude_none=True))
print(u.model_dump(exclude_defaults=True))
print(u.model_dump(exclude_unset=True))

u1 = UserProfile(username='ramanshu', email='ramanshu@gmail.com', bio='xyz')
print(u1)
print(u1.model_dump(exclude_defaults=True))
print(u1.model_dump(exclude_unset=True))

u1.model_dump

print('~~'*30)
## filtering using secrtestr

class UserProfile(BaseModel):
    username: str
    email: str
    password: SecretStr = Field(exclude=True)
    role: str = 'Student'
    bio: str | None = None
    phone: str | None = None

u = UserProfile(username='ramanshu', password='abc@123',email='ramanshu@gmail.com')
print(u)

print(u.model_dump(include={"username", "role", "password"}))
print(u.model_dump(exclude={"email"}))
print(u.model_dump(exclude_none=True))
print(u.model_dump(exclude_defaults=True))
print(u.model_dump(exclude_unset=True))

print('=='*20)
# Reading json file

from pydantic import BaseModel, TypeAdapter
from datetime import date
from uuid import UUID
from pathlib import Path

class StudentRecord(BaseModel):
    id: UUID
    name: str
    date_of_birth: date
    gpa: float
    course: str | None = None
    department: str
    fees_paid: bool

# reading data file

r_json = Path(r'C:\Git_Practice\fastapi\data\students_v1.json').read_text()     # file data

print(r_json)


print('~'*30)
# Adapter creation
stud_adapter = TypeAdapter(list[StudentRecord])     # from file -> data validate like BaseModel

students = stud_adapter.validate_json(r_json)       # deserialization: file -> obj
print(students)

print('-'*40)

for s in students:
    print(s)

print('-'*40)

for s in students:
    print(f'name: {s.name}, course: {s.course}')

print('~'*40)
# Nested Model

from pydantic import BaseModel

class Address(BaseModel):
    city: str
    pincode: str

class Student(BaseModel):
    name: str
    address: Address

s = Student(name='ramanshu', address={"city": "pune", "pincode": "411111"})
print(s)

print(s.address.city)

print(s.model_dump())
print(s.model_dump(exclude={"address":{"pincode"}}))

print('*'*40)

class OrderItem(BaseModel):
    name: str
    price: float
    internal_cost: float

class Order(BaseModel):
    customer: str
    items: list[OrderItem]

o = Order(customer='Ramanshu', items=[{"name":"Book", "price":500, "internal_cost":200},{"name":"Pen", "price":100, "internal_cost":40}])

print(o)

print(o.model_dump())       # dict format

print(o.model_dump(exclude={"items" : {"__all__" : "internal_cost"}}))


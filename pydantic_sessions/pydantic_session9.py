from pydantic import BaseModel, ValidationError, ConfigDict

# extra='ingnore'
#  If unkwown field pass then it ignore that filed in output just return known field in output

class SimpleConfig1(BaseModel):
    model_config = ConfigDict(extra='ignore')
    temperature : float = 0.7

print('Scenario 1', '-'*30)
c1 = SimpleConfig1(abc=1.5)  # known field return and unkown field ignored
print(c1)

print('Scenario 2', '-'*30)
c2 = SimpleConfig1(temperature=3.8)
print(c2)

print('='*40)


# extra='forbid'
# if unkown field pass in output then it return VALIDATIONERROR 

class SimpleConfig2(BaseModel):
    model_config = ConfigDict(extra='forbid')
    temperature : float = 0.7

print('Scenario 1', '-'*30)
c1 = SimpleConfig2(temperature=3.5)
print(c1)

print('Scenario 2', '-'*30)
try:
    SimpleConfig2(abc='as')
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('='*40)

# extra='allow'
# if unkown field pass in output then it return both known and unknown fields 

class SimpleConfig3(BaseModel):
    model_config = ConfigDict(extra='allow')
    temperature : float = 0.7

print('Scenario 1', '-'*30)
c1 = SimpleConfig3(abc=3.5)
print(c1)

print('='*40)

# strict=True
# Strict Mode Vs. Lax Mode

# Lax Mode
class StrictMode(BaseModel):
    age: int
    active: bool

s = StrictMode(age='21', active=1)
print(s)

print('-'*40)

# Strict Mode
class StrictMode(BaseModel):
    model_config = ConfigDict(strict=True)
    age: int
    active: bool

try:
    StrictMode(age='21', active=1)
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], err['msg'])

print('='*35)

# Validation with @model_validate()
# model_validate() is a Pydantic method used to validate incoming Python data and convert it into a Pydantic model instance.
# You provide data (input) → Pydantic checks it → Pydantic validates the fields → Pydantic creates a model instance if validation succeeds.

class SimpleConfig3(BaseModel):
    model_config = ConfigDict(extra='allow')
    temperature : float = 0.7

try:
    SimpleConfig3.model_validate({'temperature':'12.4'}, strict=True)
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('='*35)

# validate_assignment = True
# validate_assignment=True tells Pydantic to validate a field whenever you modify its value after creating the model object.

class MutableStudent(BaseModel):
    name: str
    age: int

ms = MutableStudent(name='Ramanshu', age=22)
print(ms)
ms.age = 'not age'
print(ms)

print('-'*35)


class FixedStudent(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    name: str
    age: int

fs = FixedStudent(name='Ramanshu', age=21)
print(fs)
fs.age = '23'
print(fs)
try:
    fs.age = 'not age'
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('='*35)


# frozen=True

class FrozenStudent(BaseModel):
    model_config = ConfigDict(frozen=True)
    name: str
    age: int

fs = FrozenStudent(name='Ramanshu', age=21)
print(fs)

try:
    fs.age = 23
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('='*35)

# model_copy()

fs1 = fs.model_copy(update={'age': 25})
print(fs)
print(fs1)

print('-'*35)

# shallow copy

class Pocket(BaseModel):
    items : list[str]

p = Pocket(items=['money'])
print(p)
p1 = p.model_copy()
p1.items.append('keys')
print(p)
print(p1)

print('-'*35)

# deep copy

class Bag(BaseModel):
    items: list[str]

b = Bag(items=['cloths'])
print(b)
b1 = b.model_copy(deep=True)
b1.items.append('shoes')
print(b)
print(b1)

print('='*35)
# Issue: 
# if you use model_copy(update=...)
# then it skips update validation
# Tell me how to enable this validation using "model_validation"

class Cust(BaseModel):
    name: str
    age: int

c = Cust(name='Ramanshu', age=21)
print(c)

# 1 WAY
print('Scenario 1','-'*35)
c1 = Cust.model_validate(c.model_copy(update={"age": 23}).model_dump())
print(c1)

print('Scenario 2','-'*35)
c2 = Cust.model_validate(c.model_copy(update={"age": '23'}).model_dump())
print(c2)

print('Scenario 3','-'*35)
try:
    c3 = Cust.model_validate(c.model_copy(update={"age": 'no age'}).model_dump())
    print(c3)
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*35)

# 2 WAY
c4 = Cust.model_validate(c.model_dump() | {"age": 23})
print(c4)

print('='*35)

# model convenience flags

class User(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True,
                              str_min_length=2,
                              str_to_upper=True)
    username: str
    city: str

print('Scenario 1', '-'*35)
u = User(username=' ramanshu ', city='    Mumbai')
print(u)

print('Scenario 2', '-'*35)
u1 = User(username='    DVSD', city='Pune')
print(u1)

try:
    User(username='', city=47043)
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('='*35)

'''
use_enum_value=True
validate_default=True
coerce_numbers_to_str=True
from_attributes=True
arbitrary_types_Allowed=True
'''

# use_enum_value=True
# Purpose: 	Stores Enum values instead of Enum members

from enum import Enum

class OrderStatus(Enum):
    PENDING = 'pending'
    COMPLETED = 'completed'

class Order(BaseModel):
    model_config = ConfigDict(use_enum_values=True)
    status : OrderStatus = 'pending'

o = Order(status='pending')
print(o)

o1 = Order(status=OrderStatus.COMPLETED)
print(o1)

o2 = Order()
print(o2)

try:
    Order(status='rejected')
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('='*35)

# validate_default=True
# Purpose: Validates default field values

class Order1(BaseModel):
    model_config = ConfigDict(validate_default=True)
    id: int = 'ABC'     # '101' valid bcz LAX Mode

i = Order1(id=123)
print(i)

try:
    i1 = Order1()
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*35)
class Order2(BaseModel):
    model_config = ConfigDict(validate_default=True)
    id: int = 101

i = Order2(id=425)
print(i)

i1 = Order2()
print(i1)

print('='*35)

# coerce_numbers_to_str=True
# Purpose: Converts numbers into strings

class Product(BaseModel):
    model_config = ConfigDict(coerce_numbers_to_str=True)
    pid: str

p = Product(pid='1001')
print(p)

p1 = Product(pid=2656)
print(p1)

p2 = Product(pid='TEN')
print(p2)

print('='*35)

# from_attributes=True
# Purpose: Reads data from Python object attributes

class EmployeeData:
    def __init__(self, name, age):
        self.name = name
        self.age = age


ed = EmployeeData("Ramanshu", 'twenty')

class Employee(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    age: int

try:
    e = Employee.model_validate(ed)
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], err['msg'])
else:
    print(e)

print('-'*35)

# pydantic to pydantic
class StudentData(BaseModel):
    name: str
    age: int


class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str
    age: int


s = StudentData(name="Rahul", age=25)

s1 = StudentResponse.model_validate(s)

print(s1)

print('='*35)

# arbitrary_types_Allowed=True
# Purpose: 	Accepts custom Python object types

import numpy as np
import pandas as pd

price = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
price1 = pd.Series(np.random.randint(1,100, size=10))

list1 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

class Product(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    inc: np.ndarray
    # inc: pd.Series

p = Product(inc=price)
print(p)
print(type(p.inc))

# p1 = Product(inc=price1)
# print(p1)
# print(type(p1.inc))

try: 
    p2 = Product(inc=list1)
except ValidationError as e:
    print(e.errors()[0]['msg'])
else:
    print(p1)


# enum without model_dump and with model_dump
# data class with pydantic model using from attributes
# artibitary type with field serializer
# can we change computd filed ~
# tyr cached property ~
# alias last session field name upper lower
# alias model dump -- by alias
# aliaschoice
# alias path
# descrimenator

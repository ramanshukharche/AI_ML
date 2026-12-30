# Custom Validator for Pydantic Models
# 1.input gate: Check & clean messy or wrong data comming in
# 2. output formatter: format clean data going out

# 5 stages of validation lifecycle
# 1. @field_validator(mode='before') - pre validation
# 2. @model_validator(mode='before') - pre validation
# 3. Core type & field(...)
# 4. @model_validator(mode='after') - post validation
# 5. @field_validator(mode='after') - post validation   

from pydantic import BaseModel, field_validator, ValidationError
from typing import Any

# 1. @field_validator(mode='after') - post validation 

# mode='after' (default)
# - Pydantic validates the field first.
# - Then @field_validator(mode='after') executes.


class SimpleUser(BaseModel):
    name: str

    @field_validator('name')
    @classmethod
    def clean_name(cls, v : str) -> str:
        v = v.strip().title()
        if not v:
            raise ValueError('Name cannot be empty')
        return v

s = SimpleUser(name='  ramanshu kharche  ') 
print(s)

# invalid input
try:
    SimpleUser(name=' s')
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('-'*40)

# Multi-field validation

class Company(BaseModel):
    name: str
    email: str

    @field_validator('name')
    @classmethod
    def clean_name(cls, v : str) -> str:
        v = v.strip().title()
        if not v:
            raise ValueError('Name can not be empty')
        return v

    @field_validator('email')
    @classmethod
    def check_company_domain(cls, email: str) -> str:
        if not email.endswith('@company.com'):
            raise ValueError('Email must be a company email')
        return email


c = Company(name='  ramanshu kharche  ', email='ramanshu@company.com')
print(c)

# invalid input
try:
    Company(name='  ', email='ramanshu@gmail.com')
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('-'*40)

# Forget to return the value in validator(v)
class Company(BaseModel):
    name: str
    email: str

    @field_validator('name')
    @classmethod
    def clean_name(cls, v : str) -> str:
        v = v.strip().title()
        if not v:
            raise ValueError('Name can not be empty')

c = Company(name='  ramanshu kharche  ', email='ramanshu@company.com')
print(c)

print('='*40)


# 2. @field_validator(mode='before') - pre validation

# User Input
#     ↓
# @field_validator(mode='before')
#     ↓
# Pydantic Field Validation (type checking)


class Item(BaseModel):
    price: float

    @field_validator('price', mode='before')
    @classmethod
    def check_price(cls, v : Any) -> Any:
        if isinstance(v, str): 
            v = v.replace('$', '').replace(',', '').strip()
        return v

p = Item(price='$1,234.56')
print(p)
print(type(p.price))

print('='*40)

# 3. @field_validator(mode='wrap')

# 1. Before handler: Receives original input and executes your custom code.
# 2. During handler: Pydantic performs normal field validation, including type conversion.
# 3. After handler: Executes only if validation succeeds. If it fails, the except block can handle the error and return a fallback.

# work flow
# 1. User provides input
#           |
#           v
# 2. Pydantic receives the input
#           |
#           v
# 3. @field_validator(mode='wrap') executes
#           |
#           v
# 4. Wrap validator receives original input (v)
#           |
#           v
# 5. Executes code before handler(v)
#           |
#           v
# 6. handler(v) is called
#           |
#           v
# 7. Pydantic performs normal field validation
#           |
#           v
#      Validation result?
#        /         \
#       /           \
#    Success       Failure
#      |              |
#      v              v
# 8. result       8. Raises
#    receives        ValidationError
#    validated       |
#    value           v
#      |           9. except block
#      v              |
# 9. Executes         v
#    code after    10. Fallback
#    handler          value returned
#      |              |
#      v              |
# 10. Returns         |
#     result          |
#      |              |
#      v              v
# 11. Final validated field value
#           |
#           v
# 12. Model instance created

class SafeStudent(BaseModel):
    age: int

    @field_validator('age', mode='wrap')
    @classmethod
    def safe_age(cls, v: Any, handler) -> int:
        print(' 1. Before Handler: ', repr(v))
        print(type(v))
        try:
            result = handler(v)
        except ValidationError as e:
            print(' Handler failed! Using fallback 18.')
            return 18
        print(' 2. After Handler: ', result)
        print(type(result))
        return result
    

s = SafeStudent(age=21)
print(s)

print('-'*40)

s1 = SafeStudent(age='unkown')
print(s1)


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

# 1. @field_validator(mode='after') - pre validation 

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
    SimpleUser(name='  ')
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

print('-'*40)


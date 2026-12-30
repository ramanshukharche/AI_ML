from pydantic import BaseModel, ValidationError, computed_field, Field, AliasPath, AliasChoices, ConfigDict
from typing import Literal, Annotated
from functools import cached_property

#  computed_field
# A computed field is a field whose value is calculated from other fields, rather than directly provided by the user.

# before
class AreaCal(BaseModel):
    width: float
    ratio: float

    @property
    def area(self) -> float:
        return self.width * self.ratio


a = AreaCal(width=5.3, ratio=8.9)
print(a.area)
print(a)

print(a.model_dump())


print('='*45)
# after
class AreaCal1(BaseModel):
    width: float
    ratio: float

    @computed_field
    @property
    def area(self) -> float:
        return self.width * self.ratio

print('Scenario 1', '-'*35)
a = AreaCal1(width=3.0, ratio=6.0)
print(a)
print(a.area)

print('Scenario 2', '-'*35)
print(a.model_dump())

print('Scenario 3', '-'*35)
c = AreaCal1(width=3.0, ratio=6.0, area='ghsgd')           
print(c)
print(c.area)

print('Scenario 4', '-'*35)
print(c.model_dump(exclude_computed_fields=True))

print('Scenario 5', '-'*35)
# try: 
#     d = AreaCal1(width=2.3, ratio=4.3)
#     d.area = 5.5
#     print(d.area)
# except ValidationError as e:
#     print(e.errors()[0]['msg'])


print('='*45)
# Assignment: Check whether we will be able to cahange computed field value
# Ans: We can not able to change computed field value directly.

# cached_property
# A computed property recalculates its value whenever you access it.

class AreaCal3(BaseModel):
    length: int
    bredth: int

    @computed_field
    @cached_property
    def area(self) -> float:
        return self.length * self.bredth

print('Scenario 1', '-'*35)
a = AreaCal3(length=4, bredth=6)
print(a)
print(a.area)
a.area = 45
print(a.area)

print(a.model_dump())

print('='*45)

# Alias
# alias allows you to use a different name for a Pydantic field when validating and serializing data.
# before
class AliasStudent(BaseModel):
    first_name: str = Field(alias='FirstName')

print('Scenario 1', '-'*35)
aa = AliasStudent.model_validate({'FirstName': 'Ramanshu'})
print(aa)

print('Scenario 2', '-'*35)
try: 
    AliasStudent(first_name='Alex')
except ValidationError as e: 
    print(e.errors()[0]['msg'])

# after
class AliasStudent1(BaseModel):
    model_config = ConfigDict(validate_by_alias=True, validate_by_name=True)
    first_name: str = Field(alias='FirstName')

print('Scenario 1', '-'*35)
a = AliasStudent1(first_name='Parker')
print(a)

print('Scenario 2', '-'*35)
b = AliasStudent1.model_validate({'FirstName': 'Justin'})
print(b)

print('Scenario 3', '-'*35)
c = AliasStudent1.model_validate({'first_name': 'Devid'})
print(c)

print('Scenario 4', '-'*35)
d = AliasStudent1.model_validate({'first_name': 'Rolex'})
print(d.model_dump())
print(d.model_dump(by_alias=True))


print('='*45)
# AliasChoices
# AliasChoices allows a field to accept multiple possible input names.

class AliasChoiceOrder(BaseModel):
    user_id: str = Field(
        validation_alias=AliasChoices('uid', 'User_ID', 'UserID'), serialization_alias="uid"
    )

print('Scenario 1', '-'*35)
ac = AliasChoiceOrder.model_validate({'uid':'123'})
print(ac)

print('Scenario 2', '-'*35)
ac = AliasChoiceOrder.model_validate({'User_ID':'456'})
print(ac)

print('Scenario 3', '-'*35)
ac = AliasChoiceOrder.model_validate({'UserID':'789'})
print(ac)

print('Scenario 4', '-'*35)
ac = AliasChoiceOrder.model_validate({'UserID':'147'})
print(ac.model_dump())
print(ac.model_dump(by_alias=True))  


print('='*45)       
# AliasPath
# AliasPath is used when the value you need is inside a nested dictionary or JSON structure.

data = {
    'student': {
        'personal_info': {
            'name': 'Egal', 
            'age': 21

        }
    }
}


class StudentPath(BaseModel):
    student_name: str = Field(
        validation_alias=AliasPath('student', 'personal_info', 'name')
    ) 

    student_age: int = Field(
        validation_alias=AliasPath('student', 'personal_info', 'age')
    )

s = StudentPath.model_validate(data)
print(s)
print(s.model_dump())
print(s.student_name)
print(s.student_age)

print('='*45) 
# discriminator
# A discriminator tells Pydantic which model to use based on a specific field's value.

# before
class UPIPayment(BaseModel):
    method: Literal['upi']
    upi_id: str

class CardPayment(BaseModel):
    method: Literal['card']
    card_no4: str

class Order(BaseModel):
    item: str
    payment: UPIPayment | CardPayment

try:
    Order(item='Mobile', payment={'method':'upi'})
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], err['msg'])

s =Order(item='Mobile', payment={'method': 'card', 'card_no4': '2345'})
print(s)


print('-'*35)
# after
Payment = Annotated[UPIPayment | CardPayment, Field(discriminator='method')]

class UPIPayment(BaseModel):
    method: Literal['upi']
    upi_id: str

class CardPayment(BaseModel):
    method: Literal['card']
    card_no4: str

class SmartOrder(BaseModel):
    item: str
    payment: Payment


try: 
    SmartOrder(item='Laptop', payment={'method': 'card'})
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], err['msg'])

s = SmartOrder(item='Laptop', payment={'method': 'upi', 'upi_id': 'rk@axix.in'})
print(s)
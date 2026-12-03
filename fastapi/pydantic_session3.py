# Numeric Constraints

from pydantic import BaseModel, Field, ValidationError
from decimal import Decimal

class TrainingPydantic(BaseModel):
    id: int = Field(gt=0, lt=1000)
    batch_size: int = Field(gt=0, multiple_of=8)
    learning_rate: float = Field(gt=0.0, lt=1.0, allow_inf_nan=False)
    budget_used: Decimal = Field(gt=0, max_digits=8, decimal_places=2)

# valid
t =  TrainingPydantic(id=10, batch_size=32, learning_rate=0.001, budget_used=150.50)
print(t)

print('-'*30)

# Invalid
try:
    TrainingPydantic(id=10, batch_size=15, learning_rate=2.001, budget_used=150.50)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f'Field: {err["loc"]}, Type: {err["type"]}, Message: {err["msg"]}')

print('>> >>'*15)

# String Constraints

from typing import Annotated
from pydantic import BaseModel, Field, ValidationError, StringConstraints

CleanStringConstraint = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
RollNumberVal = Annotated[str, StringConstraints(strip_whitespace=True, to_upper=True,  pattern=r"^[A-Za-z]{2,5}-\d{3}$")] 

class BWTClass(BaseModel):
    name: CleanStringConstraint
    roll_no: RollNumberVal

# Valid Scenario
b = BWTClass(name="  Ramanshu    ", roll_no="   ab-123")
print(b)

print('-'*30)
# invalid scenario
try:
    BWTClass(name= '     ', roll_no="dfxcwesdfv")
except ValidationError as e:
    print(f'Total number of errors found: {e.error_count()}')
    for err in e.errors():
        print(f'FIELD: {err["loc"]}, TYPE: {err["type"]}, MESSAGE: {err["msg"]}')

print('==~=='*15)


# List Constraints

from typing import Annotated
from pydantic import BaseModel, Field, ValidationError, PositiveInt

ProbVal = Annotated[float, Field(ge=0.0, le=1.0, allow_inf_nan=False)]

class NewClass(BaseModel):
    request_id: PositiveInt
    class_prob: list[ProbVal] = Field(min_length=2, max_length=10)
    embedding: list[ProbVal] = Field(min_length=3, max_length=6, repr=False)

n = NewClass(request_id=101, class_prob=[0.5, 0.8], embedding=[0.12, 0.44,0.74])
print(n)
print(n.embedding)

c = n 
print(c)
print(c.embedding)

print('-'*30)
# Invalid Scenario
try:
    NewClass(request_id=-1101, class_prob=[1.5, 0.8], embedding=[0.12, 0.44])
except ValidationError as e:
    print(f'Total number of errors found: {e.error_count()}')
    for err in e.errors():
        print(f'FIELD:, {err['loc']}, TYPE:, {err['type']}, MESSAGE:, {err['msg']}')

print('<< <<'*15)

# strict and frozen

from pydantic import BaseModel, Field, ValidationError

class StrictFrozenUser(BaseModel):
    user_id: int = Field(strict=True, frozen=True)
    val: int

# valid
s = StrictFrozenUser(user_id=10, val=20)
print(s)

print('-'*30)
# invalid strict

try:
    s1 = StrictFrozenUser(user_id="15", val=20)
except ValidationError as e:
    print(f'Total number of errors found: {e.error_count()}')
    for err in e.errors():
        print(f"{err["loc"]} ' --> '{err['type']} ' --> ' {err['msg']}")

# invalid frozen 

try:
    s2 = StrictFrozenUser(user_id=15, val=20)
    s2.user_id=25
except ValidationError as e:
    print(f'Total number of errors found: {e.error_count()}')
    for err in e.errors():
        print(f"{err["loc"]} ' --> '{err['type']} ' --> ' {err['msg']}")

# frozen class
from pydantic import BaseModel, Field, ValidationError

class StrictFrozenUser(BaseModel, frozen=True):
    user_id: int = Field(strict=True)
    val: int

try:
    s3 = StrictFrozenUser(user_id=15, val=20)
    s3.user_id=25

except ValidationError as e:
    print(f'Total number of errors found: {e.error_count()}')
    for err in e.errors():
        print(f"{err["loc"]} ' --> '{err['type']} ' --> ' {err['msg']}")

# strict class
from pydantic import BaseModel, Field, ValidationError

class StrictFrozenUser(BaseModel, strict=True):
    user_id: int = Field(strict=True)
    val: int

try:
    s4 = StrictFrozenUser(user_id='15', val=20)

except ValidationError as e:
    print(f'Total number of errors found: {e.error_count()}')
    for err in e.errors():
        print(f"{err["loc"]} --> {err['type']} --> {err['msg']}")

print('><-><'*30)

# exclude

from pydantic import BaseModel, Field, ValidationError

class Session(BaseModel):
    user_name: str
    api_key: str = Field(exclude=True)  # removes a field from serialization output (model_dump()

p = Session(user_name='ramnshuu', api_key='aapojk-473')
print(p)
print(p.model_dump())       # it returns dictionary & if any field is exclude=True then it hides that attribute
# exculde does not make attribute secure it just hides 
# https://chatgpt.com/s/t_6b0bed55eb908191958e1b9ec738c2f3
# https://chatgpt.com/s/t_6b0bed8939048191a276cd50760ca0b8

print('<<>>'*30)

## pydantic does not validate code after object creation. After obj creation pydantic model converted into normal pyhon code.
## pydantic validation only for initialization.

from pydantic import BaseModel, Field

class abc(BaseModel):
    li : list[int] = Field(default_factory=list[int], strict=True)

a = abc(li=[1,2,3,4])

a.li.append('ab')

print(a)
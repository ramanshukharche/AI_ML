from pydantic import BaseModel, field_validator, model_validator, ValidationError, BeforeValidator, AfterValidator, field_serializer, PlainSerializer, WrapSerializer, ValidationInfo, SecretStr, model_serializer, SerializationInfo, Field
from typing import Any, Annotated
from datetime import datetime, date

# ValidationInfo
class PriceValidate(BaseModel):
    min_price: float = Field(ge=0)
    max_price: float

    @field_validator("max_price")   # by default mode is after
    @classmethod
    def check_max_price(cls, v: float, info: ValidationInfo) -> float:
        if "min_price" in info.data and v < info.data["min_price"]:
            raise ValueError(f"{info.field_name} cannot be less than min_price..!")
        return v

print(PriceValidate(min_price="100", max_price="150"))

try:
    PriceValidate(min_price="100",max_price="50")
except ValidationError as e:
    print(e.errors()[0]['msg'])
print("="*40)

# 4. @model_validator(mode='after')

# 1. User provides input
#           |
#           v
# 2. Pydantic validates field data types
#           |
#           v
# 3. @field_validator(mode='after') executes
#           |
#           v
# 4. Does field validation succeed?
#        /          \
#      No            Yes
#      |              |
#      v              v
#  ValidationError   Continue
#                     |
#                     v
# 5. All field validations completed
#                     |
#                     v
# 6. Model instance is created
#                     |
#                     v
# 7. @model_validator(mode='after') executes
#                     |
#                     v
# 8. Does model validation succeed?
#        /          \
#      No            Yes
#      |              |
#      v              v
#  ValidationError   return self
#                     |
#                     v
#               Validated Model

# field_validator with mode 'Before'
# 1. User provides input
#           |
#           v
# 2. @field_validator(mode='before')
#    Executes first for its specified field
#           |
#           v
# 3. Pydantic validates field data type
#    (Type checking and conversion)
#           |
#           v
# 4. Are all fields valid?
#        /          \
#      No            Yes
#      |              |
#      v              v
#  ValidationError   Continue
#                     |
#                     v
# 5. Model instance is created
#                     |
#                     v
# 6. @model_validator(mode='after')
#    Executes
#                     |
#                     v
# 7. Custom model-level validation
#                     |
#                     v
# 8. Validation successful?
#        /          \
#      No            Yes
#      |              |
#      v              v
#  ValidationError   return self
#                     |
#                     v
#               Validated Model

# IF YOUR PROGRAM DOES NOT HAVE @field_validator THEN THAT STEP WILL BE SKIPPED

class VacationDates(BaseModel):
    start: date
    end: date

    @model_validator(mode='after')
    def check_dates(self) -> Self:
        if self.end < self.start:
            raise ValueError('End date should be less than start date')
        return self

# Scenario 1
print(VacationDates(start='2026-11-01', end='2026-11-24'))

print('Scenario 2','-'*40)
try:
    VacationDates(start='2026-11-24', end='2026-11-01')
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('Scenario 3','-'*40)
try:
    VacationDates(start='2026-11-02', end='2026-11-45')
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('Scenario 4','-'*40)
try:
    VacationDates(start=1234567, end='2026-11-01')
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('Scenario 5','-'*40)
# try:
#     VacationDates(start=2026-11-01, end=2026-11-07)
# except ValidationError as e:
#     print(e.errors()[0]['msg'])

print('='*50)


# 5 model_validator(mode='before')

class LLMJob(BaseModel):
    prompt: str

    @model_validator(mode='before')
    @classmethod
    def map_values(cls, data: Any) -> Any:
        if isinstance(data, dict) and 'question' in data and 'prompt' not in data:
            return {**data, 'prompt': data['question']}
        return data

print('Scenario 1','-'*40)
print(LLMJob(question='Explain RAG ?'))
# Here, question='Explain RAG ?' --> this is dict in dict unpack format, it is like {'question':'Explain RAG ?'}
# In this, first question going to def func where condition check if it true then it goes towords pydantic

print('Scenario 2','-'*40)
print(LLMJob(prompt='Explain RAG ?'))

print('Scenario 3','-'*40)
print(LLMJob(prompt='Explain RAG ?', question='Explain LLM ?'))

print('Scenario 4','-'*40)
print(LLMJob(question=''))

print('Scenario 5','-'*40)
try:
    LLMJob(question=1234567)
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('Scenario 6','-'*40)
try:
    LLMJob(question=None)
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('Scenario 7','-'*40)
try:
    LLMJob()
except ValidationError as e:
    print(e.errors()[0]['msg'])


print('='*50)

# Resusable Function

# Before And After Validator
# BeforeValidator: 	Runs custom logic before Pydantic's normal validation.
# AfterValidator: 	Runs custom logic after Pydantic's normal validation.

def parse_currency(v: Any) -> Any:
    return v.replace('$', '').replace(',', '').strip() if isinstance(v, str) else v     # this is if-else comprehension

RupeeValidator = Annotated[float, BeforeValidator(parse_currency), AfterValidator(lambda x: round(x, 2)) ]

class Invoice(BaseModel):
    price: RupeeValidator
    item: str

print(Invoice(price='$13,456.1234', item='laptop'))

print('='*50)

# WrapValidator
# WrapValidator: Gives control over the entire validation process, including calling normal validation when needed. 
# In Another Way --> To control validation and optionally call normal validation

from datetime import datetime, date
from typing import Any, Annotated
from pydantic import BaseModel, ValidationError, WrapValidator

def parse_flex_date(v: Any, handler) -> date:
    try:
        return handler(v)
    except ValidationError:
        if isinstance(v, str): 
            return datetime.strptime(v.strip(), '%d%m%Y').date()        # convert str --> date
        raise

FlexibleDate = Annotated[date, WrapValidator(parse_flex_date)]

class StudentExam(BaseModel):
    name: str
    exam_date: FlexibleDate

print('Scenario 1','-'*40)
print(StudentExam(name='Ramanshu', exam_date='2027-11-12'))

print('Scenario 2','-'*40)
print(StudentExam(name='Ramanshu', exam_date='  11012027  '))

print('Scenario 3','-'*40)
try: 
    print(StudentExam(name='Alex', exam_date='11/12/2027'))
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('Scenario 4','-'*40)
try: 
    print(StudentExam(name='Alex', exam_date='  11/12/2027  '))
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('Scenario 5','-'*40)
try: 
    print(StudentExam(name='Alex', exam_date='  2027-12-11  '))
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('Scenario 6','-'*40)
try: 
    print(StudentExam(name='Alex', exam_date='  2027/12/11  '))
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('Scenario 7','-'*40)
try: 
    print(StudentExam(name='Alex', exam_date='  20271211  '))
except ValidationError as e:
    print(e.errors()[0]['msg'])

print('='*50)

# Serializer
# field_serializer
# https://chatgpt.com/s/t_6b2b5c350df88191969cca45b733ae90

class ExamScore(BaseModel):
    name: str
    mark: float

    @field_serializer('mark', when_used='json')
    def valid_mark(self, v: float) -> float:
        return round(v, 2)

es = ExamScore(name='Ramanshu', mark=88.87654)
print(es.model_dump())
print(es.model_dump(mode='json'))
print(es.model_dump_json())

print('='*50)

# PlainSerializer
def parse_currency(v: Any) -> Any:
    return v.replace('$', '').replace(',', '').strip() if isinstance(v, str) else v     # this is if-else comprehension

RupeeValidator = Annotated[
    float,
    BeforeValidator(parse_currency),
    AfterValidator(lambda x: round(x, 2))
]

FormattedDoller = Annotated[
    RupeeValidator,
    PlainSerializer(lambda v: f'${v: .2f}', when_used='json')
]

class Bill(BaseModel):
    amount: FormattedDoller 

b = Bill(amount='$1,231.345678')
print(b.model_dump())   # output: 1231.34
print(b.model_dump(mode='json')) # output: $1231.34


print('='*50)

class SafeProviderConfig(BaseModel):
    provider: str
    api_key: SecretStr
    fallback: str | None=None

    @model_serializer(mode='wrap')
    def uppercase_in_json(self, handler, info: SerializationInfo) -> dict:
        data = handler(self)
        if info.mode == 'json' and 'provider' in data:
            data['provider'] = data['provider'].upper()
        return data

cfg = SafeProviderConfig(provider='openai', api_key='sk-secret')
print('Python mode: ', cfg.model_dump(exclude={'api_key'}))
print('Python mode: ', cfg.model_dump(mode='json', exclude={'api_key'}, exclude_none=True))

print('='*50)

class ProblemProviderConfig(BaseModel):
    provider: str
    api_key: SecretStr
    fallback: str | None=None

    @model_serializer
    def custom_func(self) -> dict:
        return {'provider': self.provider,
                'api_key': self.api_key.get_secret_value(),
                'fallback': self.fallback}

ppc = ProblemProviderConfig(
    provider='GPT',
    api_key='sd3uwyuwhjn23'
)

print(ppc.model_dump(exclude={'api_key'}, exclude_none=True))
 
print('='*50)

# Assignment
"""
1. Create `UserSignup(username, password, confirm_password)` using `@field_validator` (password length `>= 8` and contains a digit) and `@model_validator(mode='after')` (matching passwords).
2. Build a reusable `CleanTagList = Annotated[list[str], BeforeValidator(...)]` that splits a comma-separated string into lowercase, stripped, deduplicated tags.
3. Create `PredictionLog(label: str, confidence: float | None = None)` with `@field_serializer('confidence', when_used='json-unless-none')` rounding to 3 decimals.
"""
# 1. Create `UserSignup(username, password, confirm_password)` using `@field_validator` (password length `>= 8` and contains a digit) and `@model_validator(mode='after')` (matching passwords).
from pydantic import BaseModel, field_validator, model_validator

class UserSignup(BaseModel):
    username: str
    password: str
    confirm_password: str

    @field_validator('password')
    @classmethod
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")

        if not any(char.isdigit() for char in v):
            raise ValueError("Password must contain a digit")

        return v

    @model_validator(mode='after')
    def match_passwords(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")

        return self


user = UserSignup(
    username="Ramanshu",
    password="Ramanshu@123",
    confirm_password="Ramanshu@123"
)

print(user)
print("><"*30)
#2. Build a reusable `CleanTagList = Annotated[list[str], BeforeValidator(...)]` that splits a comma-separated string into lowercase, stripped, deduplicated tags.


from typing import Annotated
from pydantic import BaseModel, BeforeValidator

def clean_tags(v):
    if isinstance(v, str):
        tags = v.split(",")

        tags = [tag.strip().lower() for tag in tags]

        return list(dict.fromkeys(tags))

    return v


CleanTagList = Annotated[
    list[str],
    BeforeValidator(clean_tags)
]


class Product(BaseModel):
    tags: CleanTagList


p = Product(tags=" Python, AI, python, ML, AI ")

print(p)
print(">>"*20)
#3. Create `PredictionLog(label: str, confidence: float | None = None)` with `@field_serializer('confidence', when_used='json-unless-none')` rounding to 3 decimals.
from pydantic import BaseModel, field_serializer

class PredictionLog(BaseModel):
    label: str
    confidence: float | None = None

    @field_serializer(
        'confidence',
        when_used='json-unless-none'
    )
    def round_confidence(self, v):
        return round(v, 3)


p = PredictionLog(
    label="Positive",
    confidence=0.987654
)

print(p.model_dump())
print(p.model_dump(mode='json'))
print(p.model_dump_json())

print(">->"*20)


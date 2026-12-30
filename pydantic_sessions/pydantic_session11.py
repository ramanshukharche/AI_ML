from textwrap import indent

from pydantic import BaseModel, ConfigDict, Secret, ValidationError, validate_call, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Annotated
import json

# @validate_call

# before
def no_of_cars(name: str, cars: int) -> str:
    return f'Customer {name} has {cars} cars.'

print(no_of_cars('Ramanshu', 'Ten'))

print('-'*35)

# after
@validate_call
def no_of_cars1(name: str, cars: int) -> str:
    return f'Customer {name} has {cars} cars.'

try: 
    print(no_of_cars1('Ramanshu', 'Ten'))
except ValidationError as e:
    print(e.errors()[0]['loc'], ' ', e.errors()[0]['msg'])

print('-'*35)

@validate_call
def no_of_cars2(
    name: Annotated[str, Field(min_length=2)], 
    cars: Annotated[int, Field(ge=1)]
) -> str:
    return f'Customer {name} has {cars} cars.'


print('Scenario 1','-'*30)
print(no_of_cars2('Alex', 7))


print('Scenario 2','-'*30)
try: 
    print(no_of_cars2('A', 0))
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], ' ', err['msg'])

print('Scenario 3','-'*30)
try: 
    print(no_of_cars2('Devid', 'Hundred'))
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], ' ', err['msg'])

print('='*40)

# @validate_return | ConfigDict

@validate_call(validate_return=True, config=ConfigDict(strict=True))
def sum(a: int, b: int) -> int:
    return a + b

print('Scenario 1','-'*30)
print(sum(10, 20))

print('Scenario 2','-'*30)
try: 
    print(sum('10', '100'))
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], ' ', err['msg'])

print('Scenario 3','-'*30)
try:
    print(sum('x', 45))
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], ' ', err['msg'])

print('='*40)

# pydantic-settings

'''
DEV -> DEVELOPMENT
REVIEW
PRODUCTION

-STAGIMNG -> DEV, QA, UAT
-PRODUCTION -> GO LIVE
'''

import os

os.environ['PORT']= '8000'
os.environ['MOdel_NAME']= 'gpt-4'
os.environ['API_KEY']= 'hdhc-cfst-xvxc'

model_port = os.getenv('PORT')
print(model_port)

print('-'*35)

class SimpleSettings(BaseSettings):
    port: str
    model_name: str
    api_key: str

s = SimpleSettings()
print(s)

print('-'*35)

# using .env file 
# file_path: C:\Git_Practice\fastapi\.env

class FileEnvSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file= r"C:\Git_Practice\fastapi\.env",
        env_file_encoding='utf-8',
        extra='ignore',
        strict=True,
        validate_assignment=True
    )

    port: int = 3000
    api_key: SecretStr
    model_name: str

f = FileEnvSettings()
print(f)

print('-'*35)

print(f.model_dump())

print('-'*35)

print(f.model_dump_json())

print('-'*35)

# Try How can you change env configuration value on the fly
f1 = FileEnvSettings(port=7777)
print(f1)

print('-'*35)

f2 = FileEnvSettings(version='2.0')     # extra='ignore
print(f2)
print('-'*35)

try:
    FileEnvSettings(port='asd7')        # strict=True
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], ' ', err['msg'])
print('-'*35)

try: 
    f3 = FileEnvSettings()
    f3.model_name=6716      # validation_assignment
except ValidationError as e:
    for err in e.errors():
        print(err['loc'], ' ', err['msg'])
else:
    print(f3)

print('='*35)

# Environment specific configuration  

"""
environment specific
DEV_API_KEY 
PROD_API_KEY 

DEV_LLM__API_KEY 

DEV_DB__API_KEY

"""

class LLMSub(BaseModel):
    model: str
    temperature: float = 0.7

class PrefixSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix= 'DEV_',
        env_nested_delimiter= '__',
        extra= 'ignore'
    )

    api_key: SecretStr
    llm: LLMSub = Field(default_factory='LLMSub')

os.environ['DEV_API_KEY']= 'asfc-lkjj-qwnem'
os.environ['DEV_LLM__MODEL']= 'sonet-5'


p = PrefixSettings()
print(p)

print(p.model_dump())


# https://chatgpt.com/s/t_6b30d1f463d08191b0a39af34ca1ee5d
print('='*35)


from pydantic import BaseModel, SecretStr, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


# Nested LLM configuration
class LLMSettings(BaseModel):
    model: str = "gpt-4.1"
    temperature: float = 0.7
    max_tokens: int = 1000


# Nested database configuration
class DatabaseSettings(BaseModel):
    host: str = "localhost"
    port: int = 5432
    database: str = "ai_app"


# Common application settings
# class AppSettings(BaseSettings):

#     api_key: SecretStr

#     debug: bool = False
#     log_level: str = "INFO"

#     llm:  LLMSettings = Field(default_factory=LLMSettings)

#     database: DatabaseSettings = Field(
#         default_factory=DatabaseSettings
#     )


# DEVELOPMENT CONFIGURATION
class DevelopmentSettings(BaseSettings):

    model_config = SettingsConfigDict(
        env_prefix="DEV_",
        env_nested_delimiter="__",
        env_file=r"C:\Git_Practice\fastapi\.env.development",
        extra="ignore"
    )

    api_key: SecretStr
    debug: bool = False
    log_level: str = "INFO"
    llm:  LLMSettings = Field(default_factory=LLMSettings)
    database: DatabaseSettings = Field(
        default_factory=DatabaseSettings
    )


# REVIEW CONFIGURATION
class ReviewSettings(BaseSettings):

    model_config = SettingsConfigDict(
        env_prefix="REVIEW_",
        env_nested_delimiter="__",
        env_file=r"C:\Git_Practice\fastapi\.env.review",
        extra="ignore"
    )

    api_key: SecretStr
    debug: bool = False
    log_level: str = "INFO"
    llm:  LLMSettings = Field(default_factory=LLMSettings)
    database: DatabaseSettings = Field(
        default_factory=DatabaseSettings
    )


# PRODUCTION CONFIGURATION
class ProductionSettings(BaseSettings):

    model_config = SettingsConfigDict(
        env_prefix="PROD_",
        env_nested_delimiter="__",
        env_file=r"C:\Git_Practice\fastapi\.env.production",
        extra="ignore"
    )

    api_key: SecretStr
    debug: bool = False
    log_level: str = "INFO"
    llm:  LLMSettings = Field(default_factory=LLMSettings)
    database: DatabaseSettings = Field(
        default_factory=DatabaseSettings
    )

d = DevelopmentSettings()
print(d.model_dump_json(indent=2))
print('-'*35)

r = ReviewSettings()
print(r)
print('-'*35)

p = ProductionSettings()
print(p)
print('-'*35)

print('='*35)
# model_json_schema()
# Field(description=)

class LLMExport(BaseModel):
    topic: str = Field(description="Main topic of model")
    temperature: float = Field(ge=0.0, le=1.0, description="Model Temperature Setting")
    tags: list[str] = Field(default_factory=list, 
    description="Required Tags")

print(LLMExport.model_json_schema())

print("-" * 35)

print(json.dumps(LLMExport.model_json_schema(),indent=3))
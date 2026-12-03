# Literal

from typing import Literal
from pydantic import BaseModel, ValidationError

class Student(BaseModel):
    name: str
    mode: Literal['Online', 'Offline']

s = Student(name='Ramanshu', mode='Online')
print(s)

try: Student(name='Ramanshu', mode='Hybrid')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(' <<< '*20)
# Enum

from enum import StrEnum
from pydantic import BaseModel, ValidationError

class FeeStatus(StrEnum):
    PAID = 'paid'
    PENDING = 'pending'
    FAIL = 'fail'

class StudentStatus(BaseModel):
    name: str
    status: FeeStatus

s1 = StudentStatus(name='Ramanshu', status='paid')
print(s1)   

s1 = StudentStatus(name='Ramanshu', status=FeeStatus.PAID)
print(s1)

try: StudentStatus(name='abc', status='xyz')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(' ~-~ '*20)
# UUID

from uuid import UUID
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: UUID
    name: str

u = User(id='61df4e0e-1392-49cf-8c45-ee7b0e9176c0', name='Ramanshu')
print(u)

try: User(id='sjdjs', name='abc')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(' >>> '*20)
# Date Validation

## PastDate / PastDateTime

from pydantic import BaseModel, ValidationError, PastDate
from datetime import date

class ProductMfg(BaseModel):
    prod_name: str
    mfg_date: PastDate

p1 = ProductMfg(prod_name='Bun Maska', mfg_date='2026-11-30')
print(p1)

try: ProductMfg(prod_name='Bun Maska', mfg_date='2027-12-02')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(' ~~ '*20)
## FutureDate / FutureDateTime

from pydantic import BaseModel, ValidationError, FutureDate
from datetime import date

class ProductExp(BaseModel):
    prod_name: str
    exp_date: FutureDate

p2 = ProductExp(prod_name='Kesar Dudh Masala', exp_date='2027-12-07')
print(p2)

try: ProductExp(prod_name='Kesar Dudh Masala', exp_date='2026-02-02')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(' ~~ '*20)
## AwareDateTime

from pydantic import BaseModel, ValidationError, AwareDatetime
from datetime import date

class LoginEvent(BaseModel):
    user: str
    login_time: AwareDatetime
    location: str

l = LoginEvent(user='ramanshu', login_time='2026-12-03T06:00:00+05:00', location='India')
print(l)

l1 = LoginEvent(user='justin', login_time='2026-12-03T06:00:00-05:00', location='USA')
print(l1)

l = LoginEvent(user='ramanshu', login_time='2026-12-03T06:00:00Z', location='UK')
print(l)

try: LoginEvent(user='alex', login_time='2026-12-03T06:00:00', location='N.A')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")


print(' ~~ '*20)
## timedelta

from datetime import datetime, timedelta

registration_date = datetime.now()
trial_period = timedelta(days=14)

expiry_date = registration_date + trial_period

print("Registration:", registration_date)
print("Trial period:", trial_period)
print("Expiry date:", expiry_date)

# https://chatgpt.com/s/t_6b0fcd20e5bc8191a6f865aafce71e55
print(' ~~ '*20)
## NaiveDatetime

from pydantic import BaseModel, NaiveDatetime

class Event(BaseModel):
    event_time: NaiveDatetime

e = Event(
    event_time="2026-12-02T10:30:00"
)

print(e.event_time)

print(' <<< '*20)
# SecretStr

from pydantic import BaseModel, ValidationError, SecretStr

class AppLogin(BaseModel):
    user: str
    password: SecretStr

al = AppLogin(user='ramanshu', password='abc@xyz123')
print(al)

print(al.password.get_secret_value())

ag = al

print(ag)
print(ag.password.get_secret_value())

print(ag.model_dump())
print(ag.model_dump_json(indent=4))

print(' ~*~ '*20)
# HttpUrl

from pydantic import BaseModel, ValidationError, HttpUrl

class Website(BaseModel):
    web: HttpUrl

w = Website(web='http://www.google.com')
print(w)

w1 = Website(web='https://www.google.com')
print(w1)

try: Website(web='www.google.com')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

try: Website(web='google.com')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(' >~< '*20)
# EmailStr

from pydantic import BaseModel, ValidationError, EmailStr

class Contact(BaseModel):
    email: EmailStr

c = Contact(email="ramanshu@gmail.com")
print(c)

try: Contact(email='r.gmail.com')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(' *-* '*20)
# FilePath

from pydantic import BaseModel, ValidationError, FilePath

class FileLoader(BaseModel):
    file: FilePath

f = FileLoader(file=r'C:\Git_Practice\fastapi\pydantic_session4.py')
print(f)

try: FileLoader(file=r'Git_Practice\fastapi\pydantic_session4.py')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
       print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(' *-* '*20)
# ByteSize

from pydantic import BaseModel, ValidationError,  ByteSize

class ServerConfig(BaseModel):
    ram: ByteSize

sc = ServerConfig(ram='5GB')
print(sc)
print(sc.ram.human_readable())

# output:
#     ram=5000000000
#     4.7GiB
# because byte size convert by decimal calculation and human_readable() convert by binary calculation right
# https://chatgpt.com/s/t_6b0fe6813d008191a0ee18df145f0ad3
print(' <<< '*20)
# JSON

from pydantic import BaseModel, ValidationError, Json

class Config(BaseModel):
    data: Json[dict[str, int]]
val = '{"age":17, "class":12}'

c = Config(data=val)
print(c)
"""
PYDANTIC PRACTICE WORKSHEET
30 hands-on questions: Basic, Medium, Hard, and Company Scenarios

Based on the topics in your Pydantic practice:
- BaseModel and type validation
- Strict and lax validation
- Required, nullable, and optional fields
- Defaults, default_factory, and validate_default
- Field constraints and Decimal
- Annotated, StringConstraints, and regular expressions
- List constraints and PositiveInt
- ValidationError and errors()
- repr, frozen, and exclude

HOW TO USE THIS FILE
1. Open this file in VS Code.
2. Read one question at a time.
3. Write your solution below each TODO.
4. Run the file after completing each question.
5. Test both valid and invalid inputs.
6. Do not look for solutions immediately. First try independently.

Install Pydantic if needed:
    python -m pip install "pydantic>=2"

Note:
- This worksheet uses Pydantic v2.
- Questions are intentionally provided without complete solutions.
- For questions asking you to catch ValidationError, print error_count()
  and loop through errors() to display loc, type, and msg.
"""

from decimal import Decimal
from datetime import datetime, UTC
from uuid import UUID, uuid4
from typing import Annotated
from typing import Literal

from pydantic import (
    BaseModel,
    Field,
    ValidationError,
    ConfigDict,
    PositiveInt,
    StringConstraints,
)


# ============================================================
# BASIC LEVEL — QUESTIONS 1 TO 10
# ============================================================

# Q1. Student Registration
# Create a Student model with:
#   name: str
#   age: int
#   marks: float
# Create one valid student object and print it.
# Then try passing age as "21" and observe whether Pydantic converts it.
# TODO: Write your code below.
from pydantic import BaseModel
class Student(BaseModel):
    name: str
    age: int
    marks: float

s1 = Student(name="ramanshu", age=23, marks=88.50)
print(s1)
s2 = Student(name='yash', age='23', marks=81.60)    # LAX mode
print(s2)

print('< 1 >'*30)

# Q2. Strict Integer Validation
# Create a model named StrictEmployee.
# Add age: int using Field(strict=True).
# Test these inputs separately:
#   age=25
#   age="25"
# Catch and print ValidationError for the invalid input.
# TODO: Write your code below.

class StrictEmployee(BaseModel):
    age: int = Field(strict=True)

s1 = StrictEmployee(age=25)
print(s1)

try:
    StrictEmployee(age='25')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 2 >'*20)
# Q3. Model-Wide Strict Mode
# Create a model named StrictProduct using ConfigDict(strict=True).
# Fields:
#   product_id: int
#   price: float
#   name: str
# Test one input with correct Python types and another with strings
# for product_id and price. Observe the validation results.
# TODO: Write your code below.

from pydantic import BaseModel, ConfigDict
class StrictProduct(BaseModel):
    model_config = ConfigDict(strict=True)
    product_id: int 
    price: float
    name: str

s1 = StrictProduct(product_id=101, price=500.00, name='USB-Cable')
print(s1)

try:
    StrictProduct(product_id='111', price='1000.00', name='Earphones')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 3 >'*20)
# Q4. Required Fields
# Create a Course model with:
#   course_id: int
#   course_name: str
# Try creating an object with only course_id.
# Catch ValidationError and print the number of errors and their details.
# TODO: Write your code below.

class Course(BaseModel):
    course_id: int
    course_name: str

try:
    Course(course_id=101)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 4 >'*20)
# Q5. Nullable but Required
# Create a UserProfile model with:
#   user_id: int
#   middle_name: str | None
# Test:
#   a) middle_name is not supplied
#   b) middle_name=None
#   c) middle_name="Kumar"
# Explain in comments which cases are valid.
# TODO: Write your code below.

class UserProfile(BaseModel):
    user_id: int
    middle_name: str | None

try: 
    UserProfile(user_id=505)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

s1 = UserProfile(user_id=101, middle_name=None)
print(s1)

s = UserProfile(user_id=202, middle_name='Kumar')
print(s)

print('< 5 >'*20)
# Q6. Optional and Non-Nullable
# Create an Employee model with:
#   employee_id: int
#   department: str = "IT"
# Test creating an object without department and with department=None.
# Observe the difference.
# TODO: Write your code below.

class Employee(BaseModel):
    employee_id: int
    department: str = 'IT'

e = Employee(employee_id=101)
print(e)

try:
    Employee(employee_id=201, department=None)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 6 >'*20)
# Q7. Optional and Nullable
# Create a Customer model with:
#   customer_id: int
#   phone_number: str | None = None
# Test the model when phone_number is:
#   a) not supplied
#   b) None
#   c) "9876543210"
# TODO: Write your code below.

class Customer(BaseModel):
    customer_id: int
    phone_number: str | None = None

c = Customer(customer_id=101)
print(c)

c1 = Customer(customer_id=201, phone_number=None)
print(c1)

c2 = Customer(customer_id=110, phone_number='9876543210')
print(c2)

print('< 7 >')
# Q8. Field Description and Required Input
# Create an APIRequest model with:
#   request_text: str, with a Field description
#   user_id: int, explicitly required using Field(...)
#   note: str | None, defaulting to None and with a description
# Create a valid object and print it.
# TODO: Write your code below.

class APIRequest(BaseModel):
    request_text: str = Field(description='this is requested text')
    user_id: int = Field(...)
    note: str | None = Field(default=None, description='note desciption')

a = APIRequest(request_text="abc xyz", user_id=77)
print(a)

print('< 8 >'*20)
# Q9. Default Factory for Lists
# Create a ShoppingCart model with:
#   user_id: int
#   items: list[str] using Field(default_factory=list)
# Create two carts without supplying items.
# Add an item to the first cart and prove that the second cart stays empty.
# TODO: Write your code below.

class ShoppingCart(BaseModel):
    user_id: int
    items: list[str] = Field(default_factory=list)

c1  = ShoppingCart(user_id=22)
c1.items.append('Addidas Bat')
print(c1) 

c2  = ShoppingCart(user_id=22)
print(c2)

print('< 9 >'*20)
# Q10. Validation Errors
# Create a Product model with:
#   product_id: int
#   name: str
#   price: float
# Pass invalid values for at least two fields.
# Catch ValidationError and print:
#   e.error_count()
#   each error's loc, type, and msg
# TODO: Write your code below.
class Product(BaseModel):
    product_id: int
    name: str
    price: float

try: Product(product_id='abc', price=450.0)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")


print('MEDIUM LEVEL')
# ============================================================
# MEDIUM LEVEL — QUESTIONS 11 TO 20
# ============================================================

# Q11. Numeric Field Constraints
# Create a TrainingConfig model with:
#   experiment_id: int, greater than 0 and at most 5000
#   batch_size: int, greater than 0 and a multiple of 8
#   learning_rate: float, greater than 0 and at most 1
# Test one valid and at least three invalid combinations.
# TODO: Write your code below.

class TrainingConfig(BaseModel):
    experment_id: int = Field(gt=0, le=5000)
    batch_size: int = Field(gt=0, multiple_of=8)
    learning_rate: float = Field(gt=0, le = 1)

t = TrainingConfig(experment_id=444, batch_size=32, learning_rate=0.7)
print(t)

try: TrainingConfig(experment_id=5005, batch_size=50, learning_rate=-5)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 11 >'*20)
# Q12. Decimal Budget Validation
# Create a ProjectBudget model with:
#   budget: Decimal
# The budget must be greater than 0, have at most 9 total digits,
# and at most 2 decimal places.
# Test values such as Decimal("12500.50"), Decimal("-10.00"),
# and Decimal("12345678.999").
# TODO: Write your code below.
from decimal import Decimal

class ProjectBudget(BaseModel):
    budget: Decimal = Field(gt=0, max_digits=9, decimal_places=2 )

p = ProjectBudget(budget=12500.50)
print(p)

try: ProjectBudget(budget=-10.50)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

try: ProjectBudget(budget=12345678.999)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 12 >'*20)
# Q13. Clean Text Using StringConstraints
# Create an Annotated string type named CleanName.
# Requirements:
#   - Remove whitespace from the beginning and end.
#   - Minimum length: 2
#   - Maximum length: 30
#   - Convert text to uppercase.
# Use it in an Employee model and test "  sanket  " and " A ".
# TODO: Write your code below.
from typing import Annotated

CleanName = Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=30, to_upper=True)]

class Employee(BaseModel):
    name: CleanName 

e = Employee(name="   ramanshu    ")
print(e)

try: Employee(name="   A    ")
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 13 >'*20)
# Q14. Roll Number Using Regular Expression
# Create an Annotated string type for a roll number.
# Requirements:
#   - 2 to 5 English letters
#   - A hyphen
#   - Exactly 3 digits
#   - Ignore surrounding whitespace by stripping it
# Use pattern: ^[A-Za-z]{2,5}-\d{3}$
# Test: "ab-123", "ABCDE-999", "A-12", and "abcdef-123".
# TODO: Write your code below.
RollNoVal = Annotated[str, StringConstraints(strip_whitespace=True, pattern=r"^[A-Za-z]{2,5}-\d{3}$")]
class RollNO(BaseModel):
    roll_no: RollNoVal

r1 = RollNO(roll_no="ab-123")
print(r1)

r2 = RollNO(roll_no="ABCDE-999")
print(r2)

try: RollNO(roll_no="abcdef-123")
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

try: RollNO(roll_no="A-12")
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 14 >'*20)
# Q15. List Length and Item Validation
# Create a Prediction model with:
#   request_id: PositiveInt
#   probabilities: list of floats
# Every probability must be between 0 and 1 inclusive.
# The list must contain at least 2 and at most 10 values.
# Use Annotated and Field for item validation.
# Test valid and invalid lists.
# TODO: Write your code below.
ProCon = Annotated[float, Field(ge=0.0, le=1.0)]
class Prediction(BaseModel):
    request_id: PositiveInt
    probabilities: list[ProCon] = Field(min_length=2, max_length=10)

p = Prediction(request_id=101, probabilities=[0.11, 0.44])
print(p)

print('< 15 >'*20)
# Q16. Hide a Field from Object Representation
# Create an APIConfig model with:
#   app_name: str
#   secret_key: str, using Field(repr=False)
# Create an object and print:
#   the object
#   the secret_key attribute
#   model_dump()
# Write a comment explaining what repr=False changes and what it does not.
# TODO: Write your code below.

class APIConfig(BaseModel):
    app_name: str
    secret_key: str = Field(repr=False)

a = APIConfig(app_name='Apple Music', secret_key='AP-1245')
print(a)
print(a.secret_key)

print('< 16 >'*20)
# Q17. Exclude a Field from Serialization
# Create a LoginResponse model with:
#   username: str
#   access_token: str = Field(exclude=True)
#   email: str
# Print the object, access_token, model_dump(), and model_dump_json().
# Explain in a comment why exclude=True is not the same as repr=False.
# TODO: Write your code below.

class LoginResponse(BaseModel):
    username: str
    access_token: str = Field(exclude=True)
    email: str

l = LoginResponse(username='ramanshuu', access_token='acc-493', email='ramanshu&gmail.com')
print(l)

print(l.model_dump())
print(l.model_dump_json())

print('< 17 >'*20)
# Q18. Frozen Field
# Create an Account model with:
#   account_id: int using Field(frozen=True)
#   balance: float
# Create an object, then try to change account_id.
# Catch and display the resulting exception.
# Also try changing balance and observe the difference.
# TODO: Write your code below.

class Account(BaseModel):
    account_id: int = Field(frozen=True)
    balance: float

a = Account(account_id=123, balance=50000.00)
print(a)

try: a.account_id=206
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")


a.balance=100000.00
print(a)
    


print('< 18 >'*20)
# Q19. Validate Default Values
# Create a Server model with:
#   port: int = Field(default="8000", validate_default=True)
#   server_name: str = "localhost"
# Create an object without passing port and inspect its type.
# Then change the default port to an invalid value and observe the error.
# TODO: Write your code below.

class Server(BaseModel):
    port: int = Field(default="8000", validate_default=True)
    server_name: str = "localhost"

s = Server()
print(s)
print(type(s.port))

try: 
    Server(port='ab')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 19 >'*20)
# Q20. Error Analysis with Multiple Constraints
# Create a Registration model with:
#   username: string, stripped, uppercase, length 3 to 15
#   age: int, between 18 and 60 inclusive
#   email: str
#   password: str, minimum length 8
# Test an input that breaks at least three rules.
# Print the total error count and each error's field, type, and message.
# TODO: Write your code below.

UserNameCon = Annotated[str, StringConstraints(strip_whitespace=True, to_upper=True, min_length=3, max_length=15)]

class Registration(BaseModel):
    username: UserNameCon
    age: int = Field(ge=18, le=60)
    email: str
    password: str

try: Registration(username='r ', age=61, email='rkharche&gmail.com', password=456)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 20 >'*20)
# ============================================================
# HARD LEVEL — QUESTIONS 21 TO 25
# ============================================================

# Q21. Combined ML Training Configuration
# Create an MLTraining model with:
#   model_name: str, stripped and minimum length 3
#   version: int, greater than 0, default 1
#   learning_rate: float, greater than 0 and at most 1,
#                  and infinity/NaN must not be accepted
#   batch_size: int, positive and a multiple of 8
#   budget: Decimal, positive, max_digits=8, decimal_places=2
# Test one valid input and at least four invalid inputs.
# TODO: Write your code below.
Model = Annotated[str, StringConstraints(strip_whitespace=True, min_length=3)]
class MLTraining(BaseModel):
    model_name: Model
    version: int = Field(default=1, gt=0)
    learning_rate: float = Field(gt=0, lt=1, allow_inf_nan=False)
    batch_size: PositiveInt = Field(multiple_of=8)
    budget: Decimal = Field(gt=0, max_digits=8, decimal_places=2)

ml = MLTraining(model_name='   opus',learning_rate=0.75, batch_size=32, budget= 100000.00)
print(ml)

# invalid
try: MLTraining(model_name=' a', learning_rate=75, batch_size=21, budget=4512132.4823)
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print('< 21 >'*20)
# Q22. Dynamic Default Based on Earlier Fields
# Create a ModelMetadata model with:
#   model_name: str
#   version: int = 1
#   full_name: str generated using default_factory and the validated
#              earlier fields, in the format "model_name:version"
# Create objects with default and custom versions.
# TODO: Write your code below.

class ModelMetadata(BaseModel):
    model_name: str
    version: int = 1
    full_name: str = Field(default_factory=lambda data: f'{data['model_name']}: {data['version']}')

m = ModelMetadata(model_name='rk-105')
print(m)

m1 = ModelMetadata(model_name='rk-107', version=5, full_name='mk-107')
print(m1)

print('< 22 >'*20)
# Q23. Fresh UUID and Timestamp for Every Object
# Create a Job model with:
#   job_id: UUID generated using Field(default_factory=uuid4)
#   created_at: datetime generated using a lambda with datetime.now(UTC)
#   job_name: str
# Create two objects and verify that their UUIDs and timestamps differ.
# TODO: Write your code below.

class JobModel(BaseModel):
    job_id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    job_name: str

jm = JobModel(job_name='HR')
print(jm)

jm1 = JobModel(job_name='CEO')
print(jm1)

print(jm==jm1)


print('< 23 >'*20)
# Q24. Nested List Validation and Hidden Internal Data
# Create an Experiment model with:
#   experiment_id: PositiveInt
#   scores: list of floats, each between 0 and 1
#   internal_vectors: list of floats, hidden from repr using repr=False
#   private_notes: str, excluded from model_dump using exclude=True
# Require scores to contain 2 to 8 values.
# Test valid and invalid data. Print the object and model_dump().
# TODO: Write your code below.

ScoreVal = Annotated[float, Field(gt=0, lt=1)]


class Experiment(BaseModel):
    experiment_id: PositiveInt
    scores: list[ScoreVal] = Field(max_length=8, min_length=2)
    internal_vectors: list[float] = Field(repr=False)
    private_notes: str = Field(exclude=True)

e = Experiment(experiment_id=105, scores=[0.45,0.78,0.35], internal_vectors=[12.3, 98.25], private_notes='confidential')
print(e)

print(e.internal_vectors)

print(e.model_dump())

print('< 24 >'*20)
# Q25. Full Validation Challenge
# Create an EmployeeRecord model with:
#   employee_id: positive integer
#   name: stripped, title/uppercase text, 2 to 40 characters
#   email: string with a reasonable email-like pattern
#   experience: float, from 0 to 40 inclusive
#   salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   department: str with default "GENERAL"
#   api_secret: str excluded from serialization
#   record_id: UUID generated with default_factory
# Test:
#   a) valid employee data
#   b) invalid employee data
#   c) model_dump() output
#   d) whether two records receive different UUIDs
# TODO: Write your code below.
NameCon = Annotated[str, StringConstraints(strip_whitespace=True, to_upper=True, min_length=2, max_length=40)]
EmailCon = Annotated[str, StringConstraints(pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')]


class EmployeeRecord(BaseModel):
    employee_id: PositiveInt
    name: NameCon
    email: EmailCon
    experience: float = Field(ge=0, le=40)
    salary: Decimal = Field(gt=0, max_digits=9, decimal_places=2)
    department: str = 'GENERAL'
    api_secret: str = Field(exclude=True)
    record_id: UUID = Field(default_factory=uuid4)

e2 = EmployeeRecord(employee_id=10, name='  ramanshu', email='ramanshukharche@gmail.com', experience=4.5, salary=750000.57, api_secret='rk-ap-46546')
print(e2)

e1 = EmployeeRecord(employee_id=40, name='  yash', email='yash@gmail.com', experience=8.5, salary=120000.57, api_secret='yc-ap-165168')
print(e1)

try: EmployeeRecord(employee_id=0, name='d', email='ram*anshukharche@gmail.com', experience=45.5, salary=750000.507, api_secret='rk-ap-46546')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(e2.model_dump())

print(e2==e1)

print('< 25 >'*20)
# ============================================================
# COMPANY / REAL-WORLD SCENARIOS — QUESTIONS 26 TO 30
# These are the final five questions. Treat them like small tasks
# assigned by a software development team.
# ============================================================

# Q26. Company HR — Employee Onboarding API
# Scenario:
# Your company is building an employee onboarding API. The API receives
# employee details from a web form.
#
# Create an EmployeeOnboarding model with:
#   employee_id: PositiveInt
#   full_name: stripped string, 3 to 50 characters
#   email: string validated with a suitable email-like pattern
#   age: int, 18 to 60 inclusive
#   department: one of the strings "IT", "HR", "FINANCE", "SALES"
#   joining_salary: Decimal, greater than 0, max_digits=9, decimal_places=2
#   temporary_password: excluded from serialization
#   created_at: current UTC datetime generated separately for each object
#
# Requirements:
#   1. Test a valid employee.
#   2. Test invalid age, salary, and email.
#   3. Print validation errors clearly.
#   4. Show model_dump() and confirm the temporary password is absent.
# TODO: Write your code below.
Fname = Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=50)]
EmailVal = Annotated[str, StringConstraints(pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')]

class EmployeeOnBoarding(BaseModel):
    employee_id: PositiveInt
    full_name: Fname
    email: EmailVal
    age: int = Field(ge=18, le=60)
    department: Literal['IT', 'HR', 'FINANCE', "SALES"]
    joining_salary: Decimal = Field(gt=0, max_digits=9, decimal_places=2)
    temporary_password: str = Field(exclude=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

z = EmployeeOnBoarding(employee_id=101, full_name='Ramanshu ', email='ramanshu@gmail.com', age=20, department='IT', joining_salary=250000.22, temporary_password='abcxyz@123')
print(z)

try: EmployeeOnBoarding(employee_id=101, full_name='Ramanshu ', email='ramanshu@gmail.%com', age=17, department='IT', joining_salary=250000.252, temporary_password='abcxyz@123')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(z.model_dump())

#   4. Show model_dump() and confirm the temporary password is absent.
if "temporary_password" not in z:
    print("password is absence")
else:
    print("Password is present!")
# if we exclude=True then it does not will be seen in if-else

print('< 26 >'*20)
# Q27. E-commerce Company — Product Inventory API
# Scenario:
# An online shopping company needs to validate products before saving them.
#
# Create an InventoryProduct model with:
#   product_id: PositiveInt
#   product_name: stripped string, 3 to 60 characters
#   price: Decimal, greater than 0, max_digits=10, decimal_places=2
#   discount_percent: float from 0 to 80 inclusive
#   stock_quantity: int, greater than or equal to 0
#   tags: list[str], default_factory=list, maximum 8 tags
#   supplier_api_key: excluded from serialized output
#
# Requirements:
#   1. Create two products without tags and prove their lists are independent.
#   2. Test a product with invalid price, discount, and stock.
#   3. Print the product and its model_dump().
# TODO: Write your code below.
ProdName = Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=60)]

class InventoryProduct(BaseModel):
    product_id: PositiveInt
    product_name: ProdName
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    discount_percent: float = Field(ge=0, le=80)
    stock_quantity: int = Field(ge=0)
    tags: list[str] = Field(default_factory=list, max_length=8)
    supplier_api_key: str = Field(exclude=True)

p1 = InventoryProduct(product_id=202, product_name='Range Rover', price=24999999.99, discount_percent=5.0, stock_quantity=7, tags=['Electric', '500km Range', '4-Wheel', 'Sport Mmode'], supplier_api_key='RK-CC-46548')
print(p1)

p2 = InventoryProduct(product_id=202, product_name='BMW M5', price=19999999.99, discount_percent=5.0, stock_quantity=7, tags=['Disel', '4-Wheel', 'Sport Mmode'], supplier_api_key='RK-CC-56546')
print(p2)

try: InventoryProduct(product_id=202, product_name='BMW M5', price=19999999.999, discount_percent=95.0, stock_quantity=-7, tags=['Disel', '4-Wheel', 'Sport Mmode'], supplier_api_key='RK-CC-56546')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(p1.model_dump())

print('< 27 >'*20)
# Q28. FinTech Company — Payment Request Validation
# Scenario:
# A payment service must validate payment requests before processing them.
#
# Create a PaymentRequest model with:
#   transaction_id: UUID generated using default_factory=uuid4
#   customer_id: PositiveInt
#   amount: Decimal, greater than 0, max_digits=10, decimal_places=2
#   currency: exactly 3 uppercase letters
#   payment_method: "CARD", "UPI", or "NETBANKING"
#   idempotency_key: stripped string, length 10 to 50
#   card_secret: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Test valid CARD and UPI requests.
#   2. Test invalid amount, currency, and payment method.
#   3. Catch ValidationError and print all error details.
#   4. Verify card_secret does not appear in model_dump().
# TODO: Write your code below.
CurrencyVal = Annotated[str, StringConstraints(to_upper=True, min_length=3, max_length=3, strip_whitespace=True)]
IdemKey = Annotated[str, StringConstraints(strip_whitespace=True, min_length=10, max_length=50)]

class PaymentRequest(BaseModel):
    transaction_id: UUID = Field(default_factory=uuid4)
    customer_id: PositiveInt
    amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    currency: CurrencyVal
    payment_method: Literal['CARD', 'UPI', 'NETBANKING']
    idempotency_key: IdemKey
    card_secret: str = Field(exclude=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

pa = PaymentRequest(customer_id=101, amount=50000.01, currency='inr', payment_method='UPI', idempotency_key=' djkjnvds 5455d ', card_secret='1545' )
print(pa)

try: PaymentRequest(customer_id=101, amount=50000.011, currency='rupees', payment_method='CRYPTO', idempotency_key=' djkjnvds 5455d ', card_secret='1545' )
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

print(pa.model_dump())

print('< 28 >'*20)
# Q29. AI/ML Company — Model Training Job API
# Scenario:
# An ML platform accepts training jobs from data scientists.
#
# Create a TrainingJob model with:
#   job_id: UUID generated using default_factory
#   experiment_name: stripped string, 3 to 50 characters
#   parent_run_id: str | None (required key; None is allowed)
#   learning_rate: float, greater than 0 and at most 1,
#                  allow_inf_nan=False, default 0.001
#   batch_size: positive integer and multiple of 8
#   epochs: int, from 1 to 500
#   budget: Decimal, greater than 0, max_digits=9, decimal_places=2
#   metrics: dict[str, float] using default_factory=dict
#   access_token: excluded from serialization
#   created_at: current UTC datetime generated per object
#
# Requirements:
#   1. Create two jobs and verify different job IDs.
#   2. Test parent_run_id=None and a string run ID.
#   3. Test invalid learning rate, batch size, epochs, and budget.
#   4. Add metrics to one job and confirm the other job's dictionary
#      is not affected.
#   5. Print model_dump() and confirm access_token is absent.
# TODO: Write your code below.
ExpName = Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=50)]

class TraningJob(BaseModel):
    job_     id: UUID = Field(default_factory=uuid4)
    experiment_name: ExpName 
    parent_run_id: str | None
    learning_rate: float = Field(gt=0, le=1, allow_inf_nan= False, default=0.001)
    batch_size: PositiveInt = Field(multiple_of=8)
    epochs: int = Field(ge=1, le=500)
    budget: PositiveInt = Field(multiple_of=8)
    metrics: dict[str, float] = Field(default_factory=dict)
    access_token: str = Field(exclude=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

t1 = TraningJob(experiment_name=' operation test', parent_run_id= None, batch_size=32, epochs=250, budget=64, access_token='tk-789')

t2 = TraningJob(experiment_name=' operation flower', parent_run_id= 'fly-007', batch_size=16, epochs=125, budget=16, access_token='tk-459')

if t1.job_id == t2.job_id:
    print('Job id are same')
else:
    print('Job id are different')

print(t1.parent_run_id)
print(t2.parent_run_id)

try: TraningJob(experiment_name=' operation test', parent_run_id= None, learning_rate=1.75,batch_size=20, epochs=1050, budget=60, access_token='tk-789')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

t1.metrics.update({'HT':"Simbiotic"})

print(t1)
print(t2)

print(t1 == t2)


print(t1.model_dump())

if "access_token" not in t1:
    print('Access Token is absence')
else:
    print('Access Token is present')



print('< 29 >'*20)
# Q30. SaaS Company — User Registration and API Profile
# Scenario:
# Your company is developing a SaaS application. A registration endpoint
# receives user details and creates a public API response.

# Create two models:

# A. UserRegistration:
#   user_id: PositiveInt
#   username: stripped, uppercase string, 3 to 20 characters
#   email: string validated with a suitable email-like pattern
#   age: int, at least 18
#   password: str, minimum 10 characters, excluded from serialization
#   phone_number: str | None = None
#   account_type: "FREE", "PRO", or "ENTERPRISE"
#   created_at: current UTC datetime generated per object
#   is_active: bool = True

# B. PublicUserResponse:
#   user_id: int
#   username: str
#   email: str
#   account_type: str
#   is_active: bool
#   created_at: datetime

# Requirements:
#   1. Validate a correct registration request.
#   2. Test missing required fields and invalid values.
#   3. Test phone_number both when omitted and when None is supplied.
#   4. Ensure password is not included in serialized registration output.
#   5. Build a PublicUserResponse using only safe public data from the
#      validated registration object.
#   6. Print the public response as a dictionary and JSON.
#   7. Explain in comments why an API should return a dedicated public
#      response model instead of exposing internal fields.
# TODO: Write your code below.
NameVal= Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=20)]
#EmailVal = Annotated[str, StringConstraints(pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')]

class UserRegistration(BaseModel):
    user_id: PositiveInt
    user_name: NameVal
    email: EmailVal
    age: int = Field(gt=18)
    password: str = Field(min_length=10, exclude=True)
    phone_number: str | None = None
    account_type: Literal["FREE", "PRO", "ENTERPRISE"]
    created_at: datetime = Field(default_factory=lambda:datetime.now(UTC))
    is_active: bool = True

class PublicUserResponse(BaseModel):
    username: str
    email: str
    account_type: str
    is_active: bool
    created_at: datetime

#   1. Validate a correct registration request.
ur = UserRegistration(user_id=101, user_name='Ramanshu ', email='ramanshu@gmail.com', age= 20, password='absxyz@123', phone_number='9845231678', account_type='PRO')
print(ur)

#   2. Test missing required fields and invalid values.
try: UserRegistration(user_id=101, user_name='r', email='ramanshu@gmail.com', age= 17, phone_number='9845231678', account_type='PRO')
except ValidationError as e:
    print(f'Total number of error found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

#   3. Test phone_number both when omitted and when None is supplied.
ur1 = UserRegistration(user_id=101, user_name='Ramanshu ', email='ramanshu@gmail.com', age= 20, password='absxyz@123', account_type='PRO')
print(ur1)
ur2 = UserRegistration(user_id=101, user_name='Ramanshu ', email='ramanshu@gmail.com', age= 20, password='absxyz@123', phone_number=None, account_type='PRO')
print(ur2)

#   4. Ensure password is not included in serialized registration output.
print(ur.model_dump())

#   5. Build a PublicUserResponse using only safe public data from the validated registration object.
pu = PublicUserResponse(
    user_id=ur.user_id,
    username=ur.user_name,
    email=ur.email,
    account_type=ur.account_type,
    is_active=ur.is_active,
    created_at=ur.created_at
)

#   6. Print the public response as a dictionary and JSON.
print("\nPUBLIC RESPONSE — DICTIONARY")

print(pu.model_dump())

print("\nPUBLIC RESPONSE — JSON")

print(pu.model_dump_json(indent=4))

print('< 30 >'*20)
# ============================================================
# END OF WORKSHEET
# ============================================================
#
# SELF-CHECK AFTER COMPLETING ALL 30 QUESTIONS
#
# [ ] I can create a BaseModel and validate Python data types.
# [ ] I understand strict mode and normal/lax coercion.
# [ ] I understand required vs nullable vs optional fields.
# [ ] I can use default values and default_factory correctly.
# [ ] I can validate default values with validate_default=True.
# [ ] I can use gt, ge, lt, le, multiple_of, max_digits,
#     decimal_places, and allow_inf_nan.
# [ ] I can use Annotated and StringConstraints.
# [ ] I can write and understand simple regular expressions.
# [ ] I can validate list length and each list item.
# [ ] I understand repr=False, frozen=True, and exclude=True.
# [ ] I can catch ValidationError and inspect errors().
# [ ] I can build a model for a realistic API request and response.
#
# Recommended practice:
# For every question, test at least one valid input and one invalid
# input. For company scenarios, test missing fields, None values,
# boundary values, and serialization output.

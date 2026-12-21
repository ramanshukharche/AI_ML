from pydantic import BaseModel, Field
from uuid import UUID, uuid4
from datetime import datetime, UTC

class BaseRecord(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    status: str = "active"

class DataSet(BaseRecord):
    name: str
    rows: int
    status: str = 'ready'

class TrainedModel(BaseRecord):
    model_name: str
    accuracy: float

ds = DataSet(name= 'trainingdata.csv', rows=50000)
tm = TrainedModel(model_name='gpt-4', accuracy=0.94)

print(ds)
print(tm)

print(' >>'*20)
#----------------------------------------------------------------------------------------------
# from pydantic import BaseModel, Field, ValidationError
# from uuid import UUID, uuid4
# from datetime import datetime, UTC
# from enum import Enum

# class StatusVal(Enum):
#     ACTIVE = 'active'
#     READY = 'ready'


# class BaseRecord(BaseModel):
#     id: UUID = Field(default_factory=uuid4)
#     created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
#     status: StatusVal
#     confidence: float = Field(ge=0, le=10, allow_inf_nan=True, default=0.0)

# class DataSet(BaseRecord):
#     name: str
#     rows: int
#     status: StatusVal

# class TrainedModel(BaseRecord):
#     model_name: str
#     accuracy: float

# ds1 = DataSet(status='ready', confidence=7.5, name= 'trainingdata.csv', rows=50000)
# tm1= TrainedModel(status=StatusVal.ACTIVE, model_name='gpt-4', accuracy=0.94)

# print(ds1)
# print(tm1)

# try: 
#     DataSet(status=StatusVal.ACTIVE, confidence=-7.5, name= 'trainingdata.csv', rows=50000)
# except ValidationError as e: 
#     print(f'Total no of errors found: {e.error_count()}')
#     for err in e.errors():
#         print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

# try: 
#     TrainedModel(status='', model_name='gpt-4', accuracy=0.94)
# except ValidationError as e: 
#    print(f'Total no of errors found: {e.error_count()}')
#    for err in e.errors():
#        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

# print(' >>'*20)
#----------------------------------------------------------------------------------------------
# Generic[T] and Nested Model Work same, Find diff ?
# Nested Model means embedding one fixed Pydantic model inside another, whereas Generic[T] allows a reusable Pydantic model to accept different data types using TypeVar.
# Nested only one class support, while Generic support multiple class

# Remember this simple rule:
# - Nested Model = One model contains another model.
# - Generic Model = One reusable model accepts different types.
# - Both together = Reusable structures containing complex nested data.
from typing import TypeVar, Generic
from pydantic import BaseModel, ValidationError, Field

T = TypeVar('T')

class SimpleStudent(BaseModel):
    name: str
    gpa: float

class Response(BaseModel, Generic[T]):
    success: bool
    message: str
    data: T

r_stu = Response[SimpleStudent](success=True, message='This is Student', data={'name':'Ramanshu', 'gpa': 8.9})

print(r_stu)
print('Name: ', r_stu.data.name)

try:
    Response[SimpleStudent](success=True, message='Text Message', data={'name':101, 'gpa': 8.9})

except ValidationError as e:
    print(f'Total no of errors found: {e.error_count()}')
    for err in e.errors():
        print(f"{err['loc']} --> {err['type']} --> {err['msg']}")

class Product(BaseModel):
    p_name: str
    price: int

r_pro = Response[Product](success=True, message='This is product', data={'p_name': 'Laptop', 'price': 750000})

print(r_pro)

print(' >>'*20)
#----------------------------------------------------------------------------------------------

class BatchResult(BaseModel, Generic[T]):
    total: int
    items: list[T]

class Predict(BaseModel):
    label: str
    score: float

batch = BatchResult[Predict](
    total=2,
    items=[
        {'label':'junk', 'score': 4.5},
        {'label': 'spam', 'score': 5.2}
    ]
)

print(batch)
print(batch.items[0].label)

print('>> '*20)
#----------------------------------------------------------------------------------

InputT = TypeVar('InputT')
OutputT = TypeVar('OutputT')

class EvalRecord(BaseModel, Generic[InputT, OutputT]):
    input_data: InputT
    output_data: OutputT

class Prompt(BaseModel):
    text: str

class Answer(BaseModel):
    response: str
    confidence: float

ev = EvalRecord[Prompt, Answer](input_data={'text': 'Hi'}, output_data={'response':'Hello, buddy...', 'confidence': 2.2})

print(ev)
print(ev.output_data.response)

print('>>> '*20)
#----------------------------------------------------------------------------------
# recursive model
try: 
    class TestDemo(BaseModel):
        name: str
        sub_task: list[TestDemo] = Field(default_factory=list)

except NameError as e:
    print(e)

# To achive recursive model use model_rebuild()

class AgentTask(BaseModel):
    title: str
    completeted: bool = False
    subtask: list['AgentTask'] = Field(default_factory=list)

AgentTask.model_rebuild()

pl = AgentTask(title='Resume Build', 
               completeted= False,
               subtask=[
                   {
                       'title': 'Edu_details',
                        'subtask': [
                            {
                                'title':'Marks', 'completeted': True
                            }
                        ]
                   }
               ]             
)

print(pl)

# mutual recursive model

class Author(BaseModel):
    name: str
    books: list["Book"] = Field(default_factory=list)

class Book(BaseModel):
    title: str
    co_author: list["Author"] = Field(default_factory=list)

Author.model_rebuild()
Book.model_rebuild()

author = Author(
    name='Ramanshu', 
    books=[{'title':'Game of Throns','co_author':[{'name':'Sanket'}]}])

print(author)
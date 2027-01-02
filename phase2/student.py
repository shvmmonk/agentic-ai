from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int

data = '{"name": "Shivam" , "age": "bees"}'

student = Student.model_validate_json(data)
print(student.name)
print(student.age)

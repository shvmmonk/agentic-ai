from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, ConfigDict
import json

load_dotenv()
groq = Groq()

class Student(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str | None
    age: int | None

response = groq.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": "Extract student information from the text. If something is not mentioned use null then"},
        {
            "role": "user",
            "content": "mera naam kya hai ?",
        },
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "student",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "name": {"type": ["string","null"]},
                    "age": {"type": ["integer","null"]}
                },
                "required": ["name","age"],
                "additionalProperties": False
            }
        }
    }
)

student = Student.model_validate_json(response.choices[0].message.content)
print(student.name, student.age)
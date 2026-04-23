from pydantic import BaseModel
from typing import List


class PartData(BaseModel):
    number: int
    title: str
    description: str
    code_sections: int
    image_sections: int


class QuestionData(BaseModel):
    number: int
    question: str
    answer: str


class ReportData(BaseModel):
    # Title page
    lab_number: int
    discipline: str
    lab_title: str
    student_name: str
    group: str
    instructor_name: str
    instructor_title: str
    year: int

    # Introduction
    variant: str
    goal: str

    # Main sections
    parts: List[PartData]

    # Questions
    questions: List[QuestionData]

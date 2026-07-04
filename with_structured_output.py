from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from typing import Literal , Optional, List
from dotenv import load_dotenv

load_dotenv()

class Review(BaseModel):
    summary: str = Field(description='Summary of the review')
    sentiment: Literal['positive', 'negative', 'neutral'] = Field(description='What is the sentiment of the review')
    pros: Optional[List[str]] = Field(description='Write the pros mentioned in the review')
    cons: List[str] | None = Field(description='Write the cons mentioned in the review')
    rating: float = Field(description='Overall rating of the review',ge=0,le=5)

model = ChatGoogleGenerativeAI(model = 'gemini-3.5-flash')
model = model.with_structured_output(Review)

review1 = "This is a terrible smartphone"
review2 = "This is terribly good smartphone"
review3 = "Its battery life is short but camera is good"
review4 = "This smartphone has a good camera and performance but heat up quickly"

rs1 = model.invoke(review1)
rs2 = model.invoke(review2)
rs3 = model.invoke(review3)
rs4 = model.invoke(review4)

print(rs1)
print(rs2)
print(rs3)
print(rs4)

del model
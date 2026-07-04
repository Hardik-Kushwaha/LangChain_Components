from langchain_core.output_parsers import PydanticOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List, Optional

load_dotenv()

class Person(BaseModel):
    name: str = Field(description='Name of the person')
    age: int = Field(description='Age of the person', default=0)
    achievements: List[str] = Field(description='Achievements of the person')
    infamous: Optional[List[str]] = Field(default=None, description='Person infamous for something he did')

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')
pydantic_parser = PydanticOutputParser(pydantic_object=Person)

prompt_temp = PromptTemplate(
    template = "Explain about the {person} in short {format_instructions}",
    input_variables=['person'],
    partial_variables= {'format_instructions': pydantic_parser.get_format_instructions()}
)

chain = prompt_temp | model | pydantic_parser
result = chain.invoke({'person':'Lord Rama'})

print(result)

del chain
del model
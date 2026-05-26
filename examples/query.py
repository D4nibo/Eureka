from controller import RagFacade
from rag_enum import Models, Courses

question = 'Who are the lecturers of this course?'

# Initializing RAG-pipeline
eureka = RagFacade(model=Models.OPENAI, 
                   collection='markdown')

# Printing answer
print(eureka.ask(question, Courses.LINUX_DATA))


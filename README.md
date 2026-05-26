# Eureka

## Context
During recent years, chatbots based on Large Language Models have gained in popularity due to their capacities
to engage in human-like conversations and the wide range of tasks they can perform. Their impact has also already been shown in education, as some research shows<sup>[[1]](https://arxiv.org/abs/2405.11070)[[2]](https://dilab.gatech.edu/test/wp-content/uploads/2024/06/14-Kakar-JillWatson.pptx)</sup>. 

Based on the last statement, the question arose as to whether such a chatbot could be deployed in the context of the courses [Data Science & AI](https://bamaflexweb.hogent.be/BMFUIDetailxOLOD.aspx?a=181000&b=5&c=2), [Infrastructure Automation](https://bamaflexweb.hogent.be/BMFUIDetailxOLOD.aspx?a=181017&b=5&c=2) and [Linux for Data Scientist](https://bamaflexweb.hogent.be/BMFUIDetailxOLOD.aspx?a=181175&b=5&c=2), all given at the University-college [HOGENT](https://www.hogent.be/en/future-student/bachelors/applied-information-technology/). More precisely, could such a chatbot help students get their questions answered correctly and help lecturers reduce their workload by serving as the first point of contact?

From all of this came *Eureka*. Eureka is a chatbot prototype that was built as the result of a bachelor’s final project conducted at HOGENT during the 2024–2025 academic year. The goal of this project was to demonstrate that deploying such a chatbot could be feasible, given the constraints of education - i.e. a dynamic environment where course material can change relatively quickly, the financial constraints of the academic institution, and the fact that not all lecturers are specialists on the matter - if it is based on a Retrieval-Augmented Generation (RAG) architecture.

## Requirements

First, you will need Python v.3.12.6, as one of the dependencies ([Pillow](https://pillow.readthedocs.io/en/stable/?badge=latest) v.10.4) does not work with more recent versions.

For your convenience, a `requirements.txt` file has been provided. To install all dependencies, simply run `pip install -r requirements.txt`. We recommend using a virtual environment for this.

## Starting it up

In the folder named examples, you will find two files:
- The `insertion.py` file shows how the insertion process is initiated. An important step is choosing the appropriate chunking and extraction strategies, which are made available through `rag_enum`, aswell as the *table name* (collection) in which to store the data. It is also important to note that the PDF files to be inserted are retrieved from the `drop_zone` folder. This folder contains three subfolders, one for each course. Therefore, inserting files is as simple as placing the PDFs in the appropriate course folder and starting the insertion process, as shown in `insertion.py`.
- `query.py` shows how to ask questions. The important point here is to choose the appropriate model, which is made available through rag_enum, as well as the *table name* (collection) in which the search should be performed.

As is, the prototype requires a Hugging Face API key. If you wish to use an OpenAI model, an OpenAI API key is also required.

## Stack

The following notable technologies were used during this project:
- Python
- LangChain
- Hugging Face embeddings
- ChromaDB
- Marker
 
## Notes

I would like to thank [Bert Van Vreckem](https://github.com/bertvv), who was my supervisor during this bachelor's final project and who came up with the original idea.

In this repository, you will also find the paper written during this project. The original paper was written in dutch and is currently being translated. 

To protect the intellectual property of the course materials and their authors, neither the original course materials nor the resulting database are included in this repository. The repository only provides the code and project structure necessary to understand and run the prototype.

**Work in progress:** 
- Adding comments to the code
- Logs

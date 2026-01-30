from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

with open("prompts/physics_prompt.txt") as f:
    template = f.read()

physics_prompt = PromptTemplate(
    template=template,
    input_variables=["question"]
)

llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    temperature=0
)

physics_chain = LLMChain(
    llm=llm,
    prompt=physics_prompt
)

def parse_physics(question: str) -> str:
    return physics_chain.run(question=question)

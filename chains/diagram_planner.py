from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

with open("prompts/diagram_prompt.txt") as f:
    template = f.read()

diagram_prompt = PromptTemplate(
    template=template,
    input_variables=["scene_json"]
)

llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    temperature=0
)

diagram_chain = LLMChain(
    llm=llm,
    prompt=diagram_prompt
)

def plan_diagram(scene_json: str) -> str:
    return diagram_chain.run(scene_json=scene_json)

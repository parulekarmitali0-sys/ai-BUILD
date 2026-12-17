from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


# Automatically uses the GOOGLE_API_KEY Codespaces secret
llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0.7)
ip=input("Ask away!:\n ")
prompt = ChatPromptTemplate.from_template("Explain {topic} in two short sentences.")

chain = prompt | llm | StrOutputParser()
print("\n",chain.invoke({"topic": ip}))

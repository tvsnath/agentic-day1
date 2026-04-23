from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage,HumanMessage
load_dotenv()

llm = ChatOpenAI(model="gpt-4.1-nano",seed=6)
# llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash",seed=6)


resp1 = llm.invoke("We are building an AI system for processing medical insurance claims.")

resp2 = llm.invoke("What are the main risks in this system?")

print("\n" + "*"*50)
print(f"Response - For Question 1:")
print("\n" + "*"*50)

print(f"{resp1.content}")

print("\n\n")
print(f"Response - For Question 2:")
print("\n" + "*"*50)
print(f"{resp2.content}")
print("\n" + "*"*50)

'''
The second LLM invocation may fail or behave inconsistently without conversation history because 
most LLM APIs are stateless by default. Each request is treated as an independent call unless 
the application explicitly passes prior context.

No inherent memory between calls

LLMs do not retain prior interactions across API calls. So if the second invocation does not include 
the first question/response as part of its input prompt, the model has no awareness of 
the prior context and will respond as if it is starting fresh.

'''

messages = [
    SystemMessage(content="You are a senior AI architect reviewing production systems."),
    HumanMessage(content="We are building an AI system for processing medical insurance claims."),
    HumanMessage(content="What are the main risks in this system?")
]

response_with_history = llm.invoke(messages)

print("\n\n")
print(f"Response - For messages with history:")
print("\n" + "*"*50)
print(f"{response_with_history.content}")
print("\n" + "*"*50)

"""
Reflection:

1. Why did string-based invocation fail?
   String-based invocation fails because each LLM call is stateless.
   The second question ("What are the main risks?") depends on the context
   from the first prompt, but that context is not passed, so the model
   treats it as an independent query.

2. Why does message-based invocation work?
   Passing a list of `SystemMessage` and `HumanMessage` objects gives the model full context of
   the conversation. LangChain knows how to serialize these typed message objects into the correct
   API format (e.g., role/content pairs). The model receives a structured conversation history
   and can respond coherently, aware of everything said so far in the thread.

3. What would break in a production AI system if we ignore message history?
   - Loss of context: The model doesn't know what "this system" refers to without prior context.

   - Inconsistent responses: Each call is stateless, so the model may give contradictory or
     irrelevant answers across a multi-turn conversation.

   - Poor user experience: In workflows like claims processing or medical triage, losing context
     mid-conversation can lead to incorrect decisions, repeated prompting, and user frustration.

   - Security/compliance gaps: Important system instructions (e.g., from SystemMessage) won't be
     re-applied in follow-up calls, potentially bypassing guardrails or compliance requirements.
"""
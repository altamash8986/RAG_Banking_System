
import os

import database

from dotenv import load_dotenv

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from langchain_core.tools import tool
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain.agents import create_agent

from langgraph.checkpoint.memory import InMemorySaver


app = FastAPI(
    title="Banking AI API",
    description="AI-RAG Banking System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# pydantic
class AgentRequest(BaseModel):

    query: str = Field(
        min_length=1,
        max_length=2000
    )


# embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# chroma database
vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

print("Chroma database loaded successfully!")



# load LLM
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise RuntimeError("GROQ_API_KEY is missing from .env")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=API_KEY
)


# only for one customer now 
CUSTOMER_ID = 1



# Tools
@tool
def check_balance():
    """Check the customer's current bank account balance."""

    balance = database.get_balance(CUSTOMER_ID)

    if balance is None:
        return "Customer ID is not found."

    return f"Your current balance is ₹{balance}"


@tool
def deposit(amount: float):
    """Deposit money into the customer's bank account."""

    if amount <= 0:
        return "Deposit amount must be greater than zero."

    result = database.deposit_money(
        CUSTOMER_ID,
        amount
    )

    if isinstance(result, str):
        return result

    return (
        f"₹{amount} deposited successfully. "
        f"Current balance is ₹{result}"
    )


@tool
def withdraw(amount: float):
    """Withdraw money from the customer's bank account."""

    if amount <= 0:
        return "Withdrawal amount must be greater than zero."

    result = database.withdraw_money(
        CUSTOMER_ID,
        amount
    )

    if isinstance(result, str):
        return result

    return (
        f"₹{amount} withdrawn successfully. "
        f"Current balance is ₹{result}"
    )



# searching RAG tool
@tool
def search_bank_policy(query: str):
    """Search banking policies about minimum balance,
    withdrawal limits, fees, accounts and banking rules."""

    results = vectorstore.similarity_search(
        query,
        k=2
    )

    if not results:
        return "No relevant banking policy was found."

    context = "\n\n".join(
        result.page_content
        for result in results
    )

    return context


# transactions 
@tool
def transaction_history():
    """Show the customer's previous deposits and withdrawals."""

    transactions = database.get_transactions(CUSTOMER_ID)

    if not transactions:
        return "No transaction history found."

    return str(transactions)


tools = [
    check_balance,
    deposit,
    withdraw,
    search_bank_policy,
    transaction_history
]



# for storing memory
memory = InMemorySaver()


system_prompt = """
You are an AI Banking Assistant.

You have access to five tools:

1. check_balance
   Use this when the customer asks about their current balance.

2. deposit
   Use this when the customer wants to deposit money.

3. withdraw
   Use this when the customer wants to withdraw money.

4. search_bank_policy
   Use this for banking policies, minimum balance,
   withdrawal limits, fees and account information.

5. transaction_history
   Use this when the customer asks about previous
   deposits and withdrawals.

RULES:

- Always use the appropriate tool when necessary.
- Never invent account balances or transaction information.
- Use retrieved banking policies for policy-related questions.
- Do not claim an operation succeeded unless the tool confirms it.
- Provide concise and clear answers.
"""


# ai agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt,
    checkpointer=memory
)


# fastapi endpoints
@app.get("/")
def welcome_page():

    return {
        "status": "success",
        "message": "Banking AI API is running!"
    }


@app.post("/agent_input")
def user_input(request: AgentRequest):

    config = {
        "configurable": {
            "thread_id": "customer_1"
        }
    }

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": request.query
                }
            ]
        },
        config=config
    )

    final_message =response["messages"][-1]

    return {
        "status": "success",
        "answer": final_message.content
    }

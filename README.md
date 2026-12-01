# 🏦 AI-RAG Banking System
### An Intelligent Banking Assistant Powered by Generative AI, Retrieval-Augmented Generation (RAG), and AI Agents

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/LangChain-AI%20Framework-green" />
  <img src="https://img.shields.io/badge/LangGraph-Agent%20Orchestration-orange" />
  <img src="https://img.shields.io/badge/RAG-Implemented-purple" />
  <img src="https://img.shields.io/badge/LLM-Groq-red" />
  <img src="https://img.shields.io/badge/Vector%20Database-ChromaDB-yellow" />
  <img src="https://img.shields.io/badge/Database-SQLite-blue" />
</p>

---

## 📌 Overview

**AI-RAG Banking System** is an intelligent banking assistant that combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and AI Agents to provide conversational banking services.

Instead of relying only on predefined responses, the system uses an AI-powered agent capable of understanding user queries, selecting appropriate tools, retrieving relevant banking policies, and interacting with structured banking data.

The application integrates **FastAPI, LangChain, LangGraph, Groq LLM, ChromaDB, Hugging Face Embeddings, and SQLite** to create an intelligent banking environment.

Users can interact with the banking assistant to:

- Check account balances.
- Deposit money into accounts.
- Withdraw money from accounts.
- View transaction history.
- Ask questions about banking policies.
- Receive context-aware responses using RAG.
- Perform banking operations through AI tool calling.

The primary objective of this project is to demonstrate how modern Generative AI technologies can be integrated with traditional backend systems to build practical, tool-using AI applications.

---

## 🎯 Key Features

### 🤖 1. AI-Powered Banking Assistant
- Conversational interface powered by a Groq-hosted LLM.
- Understands natural-language banking queries.
- Uses an AI agent to determine the appropriate action.
- Provides responses based on tool outputs and retrieved information.

### 🔍 2. Retrieval-Augmented Generation (RAG)
- Retrieves relevant information from banking documentation.
- Uses Hugging Face sentence embeddings.
- Stores and searches vector embeddings using ChromaDB.
- Provides context-aware answers to banking policy questions.
- Reduces dependence on the LLM's internal knowledge for bank-specific information.

### 🧠 3. AI Agent and Tool Calling
Built using LangChain's agent functionality and LangGraph orchestration.

The agent can select tools based on the user's request.

Implemented tools:

| Tool | Functionality |
|---|---|
| `check_balance` | Retrieves the customer's account balance |
| `deposit` | Performs a deposit operation |
| `withdraw` | Performs a withdrawal operation |
| `search_bank_policy` | Retrieves relevant banking policy information using RAG |
| `transaction_history` | Retrieves previous transactions |

### 💾 4. Database Integration
- SQLite for structured banking data.
- Stores customer, account, and transaction information.
- Supports database-driven banking operations.
- Separates structured transactional data from unstructured policy documents.

### 🔄 5. Agent State Management
- Uses LangGraph's `InMemorySaver`.
- Maintains conversational state during the agent's execution.
- Supports state persistence within the running application process.

### ⚡ 6. FastAPI Backend
- Provides a Python-based API backend.
- Integrates the AI agent with application functionality.
- Uses CORS middleware for frontend-backend communication.

---

## 🏗️ System Architecture

The application combines two different information retrieval approaches:

1. **Structured data retrieval:** SQLite handles banking accounts, customer information, balances, and transactions.
2. **Unstructured data retrieval:** ChromaDB retrieves relevant information from banking policy documents using semantic similarity.

The AI agent decides which tool is appropriate for the user's query.

```mermaid
flowchart TD
    A["User"] --> B["Frontend"]
    B --> C["FastAPI Backend"]
    C --> D["LangChain AI Agent"]
    D --> E["Groq LLM"]

    E --> F{"Select Tool"}

    F --> G["Check Balance"]
    F --> H["Deposit / Withdraw"]
    F --> I["Transaction History"]
    F --> J["Bank Policy Search"]

    G --> K["SQLite Database"]
    H --> K
    I --> K

    J --> L["ChromaDB"]
    L --> M["Hugging Face Embeddings"]
    M --> N["Retrieved Policy Context"]

    K --> O["Tool Results"]
    N --> O
    O --> E
    E --> P["Response to User"]
```

---

## 🔄 How the System Works

### Step 1: User Query
The user submits a natural-language query through the frontend.

Example:

> What is my current account balance?

### Step 2: FastAPI Backend
The backend receives the request and passes the query to the AI agent.

### Step 3: AI Agent Processing
The LangChain agent uses the Groq LLM to understand the user's intent and determine which tool should be executed.

### Step 4: Tool Selection

Depending on the query, the agent selects an appropriate tool.

Examples:

- Balance query → `check_balance`
- Deposit request → `deposit`
- Withdrawal request → `withdraw`
- Transaction query → `transaction_history`
- Policy question → `search_bank_policy`

### Step 5: Data Retrieval

For banking operations, the selected tool interacts with SQLite.

For policy-related queries, the RAG pipeline retrieves relevant information from ChromaDB.

### Step 6: Response Generation

The tool returns its result to the agent. The LLM uses the available information to generate a natural-language response.

### Step 7: User Receives Response

The final response is returned through the backend to the frontend.

---

## 🧠 Understanding the RAG Pipeline

The Retrieval-Augmented Generation pipeline allows the banking assistant to answer questions using external banking documentation.

### RAG Workflow

```mermaid
flowchart TD
    A["Banking Policy Documents"] --> B["Document Processing"]
    B --> C["Text Chunking"]
    C --> D["Hugging Face Embeddings"]
    D --> E["ChromaDB Vector Store"]

    F["User Policy Question"] --> G["Query Embedding"]
    G --> H["Similarity Search"]
    E --> H
    H --> I["Relevant Context"]
    I --> J["Groq LLM"]
    J --> K["Context-Aware Answer"]
```

### RAG Components

| Component | Technology | Purpose |
|---|---|---|
| Knowledge Source | `knowledge.txt` | Contains banking policy information |
| Embedding Model | `sentence-transformers/all-MiniLM-L6-v2` | Converts text into numerical vectors |
| Vector Database | ChromaDB | Stores and retrieves vector embeddings |
| Retrieval | Semantic Similarity Search | Finds relevant information |
| Generation | Groq LLM | Generates natural-language responses |

### Why RAG?

A traditional LLM generates responses based on its learned knowledge, which may not contain the latest or application-specific banking policies.

RAG improves this process by retrieving relevant external information and providing it as context to the LLM.

This helps the assistant generate more relevant, domain-specific responses.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| SQLite | Relational database |
| Groq | LLM inference |
| LangChain | Agent creation and tool integration |
| LangGraph | Agent orchestration and state management |
| ChromaDB | Vector database |
| Hugging Face | Text embedding models |
| Sentence Transformers | Semantic text embeddings |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend interactions |
| Git & GitHub | Version control and project hosting |

---

## 📂 Project Structure

The following is an illustrative structure. Adjust it to match the actual files in your repository.

```text
RAG_Banking_System/
│
├── main.py                 # FastAPI application
├── agent.py                # AI agent configuration
├── vector_db.py            # Vector database and RAG logic
│
├── knowledge.txt           # Banking policy knowledge source
├── requirements.txt        # Python dependencies
├── .env                    # API keys (not committed)
├── .gitignore              # Ignored files
│
├── banking.db              # SQLite database (local)
├── chroma_db/              # ChromaDB storage (local)
│
└── README.md
```



---

## 🗄️ Database Design

The application uses SQLite for structured banking information.

The database is organized around three main entities:

### Customers
Stores customer-related information.

### Accounts
Stores account information, including account balances.

### Transactions
Stores transaction records, including deposits and withdrawals.


---

## 🔐 Security Considerations

Security is particularly important in banking-related applications.

The current project is an educational prototype and should not be used for real financial transactions.

Security considerations:

- API keys are stored in environment variables.
- `.env` is excluded using `.gitignore`.
- Database access is handled by backend tools.
- The application uses a configured customer ID for its current banking operations.
- Authentication and authorization need to be implemented before supporting multiple real users.
- Financial operations require additional validation, authorization, audit logging, and transaction-safety controls before production use.

**Disclaimer:** This project is developed for educational and demonstration purposes only. It is not a production-ready banking platform.

---

## 🚀 Future Improvements

The project can be extended with the following features:

- [ ] User authentication and authorization using JWT.
- [ ] Secure multi-user banking functionality.
- [ ] Role-based access control.
- [ ] Improved transaction validation and audit logging.
- [ ] PostgreSQL integration for scalable database management.
- [ ] Streaming AI responses.


---

## 🧪 Example Use Cases

The following are illustrative queries supported by the implemented banking tools and RAG functionality.

| User Query | Expected Functionality |
|---|---|
| What is my account balance? | Check balance |
| Deposit ₹5,000 into my account. | Deposit |
| Withdraw ₹1,000 from my account. | Withdrawal |
| Show my recent transactions. | Transaction history |
| What is the bank's withdrawal policy? | RAG-based policy search |
| Explain the bank's account policies. | RAG-based policy search |

---

## 🎓 Learning Outcomes

Building this project provided practical experience with:

- Integrating Large Language Models into backend applications.
- Building AI agents with LangChain.
- Understanding agent orchestration using LangGraph.
- Implementing Retrieval-Augmented Generation.
- Creating semantic search systems using vector embeddings.
- Working with ChromaDB.
- Integrating AI agents with structured databases.
- Developing APIs using FastAPI.
- Managing conversational state.
- Connecting frontend applications with AI-powered backend services.

---

## 👨‍💻 Author

**Mohd Altamash**

B.Tech Computer Science Engineering | Artificial Intelligence & Machine Learning

- GitHub: https://github.com/altamash8986
- LinkedIn: https://www.linkedin.com/in/mohd-altamash-0997592a6/

---

## ⭐ Support

If you find this project interesting or useful, consider giving the repository a ⭐ on GitHub.

Your feedback and suggestions are always welcome!

---

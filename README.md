# 🤖 Digital Twin Agent

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)
![Gradio](https://img.shields.io/badge/Gradio-FF7C00?style=for-the-badge&logo=gradio&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI_SDK-412991?style=for-the-badge&logo=openai&logoColor=white)
![Agentic AI](https://img.shields.io/badge/Agentic_AI-6366F1?style=for-the-badge)
![Tool Calling](https://img.shields.io/badge/Tool_Calling-0891B2?style=for-the-badge)


A personalized AI agent that acts as an interactive professional digital twin, powered by local Large Language Models, dynamic tool calling, and a custom agentic workflow.

Built with Python, Ollama, the OpenAI SDK, and Gradio, the agent enables recruiters, clients, and collaborators to explore my professional background, technical expertise, and AI projects through natural conversations.

Unlike traditional chatbots, the agent can interact with external tools, capture professional inquiries, and report knowledge gaps through automated notifications.

## 🖥️ Application Preview

### User Interface
![Interface](assets/demo.png)

### AI Conversation
![Conversation](assets/conversation.png)

### Agent Tool Calling
![Tool Calling](assets/tool-calling.png)

## 🎯 Project Overview

Digital Twin Agent goes beyond a traditional chatbot by integrating an agentic workflow that allows the language model to interact with external tools and perform real-world actions.



The agent uses my professional documents and personal summary as its knowledge context, enabling it to generate personalized and context-aware responses.

## ✨ Key Features

- **Conversational AI:** Natural language interactions powered by local Large Language Models.
- **Personalized Knowledge:** Responses grounded in professional CV and career information.
- **Agentic Workflow:** Dynamic decision-making and iterative tool execution.
- **Function Calling:** Structured interaction between the LLM and Python functions.
- **Lead Collection:** Captures contact information provided by interested recruiters and clients for notification.
- **Real-Time Notifications:** Sends contact details and unanswered questions through the Pushover API.
- **Knowledge Gap Identification:** Records unanswered questions through notifications to support future improvements.
- **Local LLM Inference:** Runs models locally through Ollama.
- **Interactive UI:** A customized Gradio interface with CSS styling.

## 🛠️ Technology Stack

| Technology    | Purpose                                   |
| ------------- | ----------------------------------------- |
| Python        | Core application development              |
| Ollama        | Local LLM inference                       |
| OpenAI SDK    | OpenAI-compatible API integration         |
| Gradio        | Interactive web interface                 |
| Pushover API  | Push notifications                        |
| PyPDF         | PDF document processing                   |
| JSON Schema   | Tool definitions and structured arguments |
| Python-dotenv | Environment variable management           |
| Requests      | External API communication                |
| CSS           | User interface customization              |
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🏗️ System Architecture
```
                  User
                    │
                    ▼
             Gradio Interface
                    │
                    ▼
            Agent Orchestrator
                    │
                    ▼
          Context & System Prompt
                    │
                    ▼
               Ollama LLM
                    │
           ┌────────┴────────┐
           │                 │
     Direct Response     Tool Request
           │                 │
           │                 ▼
           │          Tool Dispatcher
           │                 │
           │        ┌────────┴────────┐
           │        │                 │
           │    Record User      Record Unknown
           │      Details           Question
           │        │                 │
           │        └────────┬────────┘
           │                 ▼
           │           Pushover API
           │                 │
           │                 ▼
           │          Tool Execution Result
           │                 │
           │                 ▼
           │            Ollama LLM
           │                 │
           └────────┬────────┘
                    ▼
              Final Response
```

## 🧠 Agentic Workflow

The application implements a custom agentic loop without relying on an external agent orchestration framework.

1. The user submits a message through the Gradio interface.
2. The application constructs the conversation context using the system prompt and chat history.
3. The LLM determines whether to generate a direct response or request a tool.
4. The tool dispatcher extracts the function name and arguments.
5. The corresponding Python function is executed.
6. Tool results are appended to the conversation context.
7. The LLM evaluates the updated context and determines the next action.
8. The process continues until the model stops requesting tools and returns its response.

## 🔧 Available Tools

### Record User Details

Captures contact information provided by users interested in professional opportunities or collaboration.



Parameters:

- `email`: User's email address.
- `name`: User's name (optional).
- `notes`: Additional conversation context (optional).

### Record Unknown Question

Reports questions that the agent cannot confidently answer based on its available knowledge.



Parameters:

- `question`: The unanswered question.

Both tools integrate with Pushover to send notifications.

## 📂 Project Structure
```
digital-twin-agent/
├── app.py
├── context.py
├── tools.py
├── styles.py
├── styles.css
├── summary.txt
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

The application also requires a CV PDF configured in `context.py`.

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or later
- Ollama installed locally
- Pushover account and API credentials

### 1. Create a Virtual Environment
```
python -m venv .venv
```

Activate the environment on Windows:
```
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:
```
source .venv/bin/activate
```

### 2. Install Dependencies
```
pip install -r requirements.txt
```

### 3. Download the Language Model
```
ollama pull llama3.2:3b
```

The model can be changed through the `MODEL_NAME` variable in `app.py`.

### 4. Configure Environment Variables

Create a `.env` file in the project root:
```
PUSHOVER_USER=your_user_key
PUSHOVER_TOKEN=your_application_api_token
```

Never commit real API credentials to a public repository.

### 5. Prepare the Knowledge Context

Add your professional CV and update `summary.txt` with relevant career information.



Ensure that the PDF path in `context.py` matches your CV filename.

### 6. Start Ollama

If Ollama is not already running:
```
ollama serve
```

### 7. Launch the Application
```
python app.py
```

Open the local address displayed in the terminal.

## 💬 Example Interactions

- Tell me about your professional background.
- What are your technical skills?
- What AI projects have you worked on?
- What technologies do you specialize in?
- Are you available for professional opportunities?
- I am interested in collaborating with you. How can I get in touch?

## 📚 Engineering Concepts Demonstrated

This project demonstrates practical implementation of:

- Agentic AI
- LLM integration
- Function calling
- JSON Schema
- Dynamic tool dispatching
- Agent orchestration
- Context management
- Conversation state management
- External API integration
- Prompt engineering
- Local model inference
- Modular application architecture

## ⚠️ Current Limitations

- Response quality and latency depend on the selected model and available hardware.
- Tool selection and argument generation depend on the model's capabilities.
- Contact information is sent through notifications rather than stored in a dedicated database.
- The current knowledge context is based on supplied professional documents.
- The agentic loop requires additional safeguards for production environments.

## 🔮 Future Improvements

- Persistent lead storage using SQLite or PostgreSQL.
- Retrieval-Augmented Generation (RAG).
- Semantic search over professional documents.
- Agent observability and structured logging.
- Automated evaluation of tool-calling accuracy.
- Tool argument validation and error handling.
- Maximum iteration limits for agent execution.
- Streaming responses.
- Docker containerization.
- Cloud deployment.
- Administrative dashboard for managing leads and unanswered questions.

## 🔒 Privacy and Security

The application uses environment variables to manage sensitive credentials.



Local LLM inference is performed through Ollama. Contact information and unanswered questions may be transmitted to the external Pushover notification service when the relevant tools are invoked.



Users should avoid submitting sensitive personal information.

## 📄 License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Youssef Rifat**



Junior Generative AI Engineer



Passionate about building intelligent AI applications, autonomous agents, and practical solutions powered by Large Language Models.

---

*Building intelligent systems that go beyond conversation and take meaningful action.*





do you this is a good readme
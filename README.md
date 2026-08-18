# 🤖 Yukktha Resume Assistant

> An AI-powered Resume Assistant built with Streamlit that allows users to view a resume and interact with an LLM to ask questions about skills, projects, experience, and other resume-related information.

---

## 📌 Project Overview

The **Yukktha Resume Assistant** combines a resume PDF, a conversational interface, and an LLM to create an interactive resume experience.

Instead of manually reading a resume, a user can ask questions such as:

- Tell me about Yukktha's projects.
- What are Yukktha's technical skills?
- Summarize her experience.
- What AI/ML technologies does she know?
- Generate interview questions from the resume.
- I want to contact Yukktha.

The assistant is instructed to use the resume as its primary source of information.

The application also supports **LLM tool calling** for two specific actions:

1. **Contact Yukktha**
2. **Record information that is missing from the resume**

---

## 🎯 Main Goal

The goal of this project is to demonstrate how an LLM can be connected to a real application rather than being used only as a simple chatbot.

### Overall Flow

```text
Resume PDF
     ↓
PDF Text Extraction
     ↓
Resume Context
     ↓
System Instructions
     ↓
LLM
     ↓
Conversation
     ↓
Tool Calling
     ↓
Final Response
```

---

# 🏗️ High-Level Architecture

```text
┌───────────────────────────────────────────────────────────┐
│                    Yukktha Resume Assistant              │
└───────────────────────────────────────────────────────────┘

                         User
                           │
                           ▼
                  ┌────────────────┐
                  │  Streamlit UI  │
                  └───────┬────────┘
                          │
              ┌───────────┴────────────┐
              │                        │
              ▼                        ▼
       ┌─────────────┐          ┌─────────────┐
       │ Resume PDF  │          │ Chat History│
       └──────┬──────┘          └──────┬──────┘
              │                        │
              ▼                        │
       ┌─────────────┐                  │
       │ PDF Parser  │                  │
       └──────┬──────┘                  │
              │                        │
              ▼                        │
       ┌─────────────┐                  │
       │ Resume Text │◄─────────────────┘
       └──────┬──────┘
              │
              ▼
       ┌───────────────┐
       │ System Prompt │
       └───────┬───────┘
               │
               ▼
       ┌────────────────┐
       │   OpenRouter   │
       └───────┬────────┘
               │
               ▼
       ┌────────────────┐
       │ DeepSeek Chat  │
       └───────┬────────┘
               │
               ▼
       ┌────────────────┐
       │ Tool Decision  │
       └───────┬────────┘
               │
       ┌───────┴───────────┐
       │                   │
       ▼                   ▼
  Normal Answer         Tool Call
                           │
                 ┌─────────┴──────────┐
                 │                    │
                 ▼                    ▼
           Contact Tool       Missing Info Tool
                 │                    │
                 └─────────┬──────────┘
                           ▼
                      Tool Result
                           │
                           ▼
                          LLM
                           │
                           ▼
                    Final Response
```

---

# 🧩 Technologies Used

| Technology | Purpose |
|---|---|
| **Python** | Main application language |
| **Streamlit** | Interactive web interface |
| **OpenAI SDK** | LLM API client |
| **OpenRouter** | LLM gateway |
| **DeepSeek Chat** | Language model |
| **pypdf** | PDF text extraction |
| **python-dotenv** | Environment-variable management |
| **JSON** | Structured tool arguments and results |
| **Base64** | Displaying the PDF inside the browser |

---

# 📁 Project Structure

```text
AI_Chatbot/
│
├── yukktha_chatbot/
│   ├── chatbot.py
│   └── S_Yukktha.pdf
│
├── .env
├── requirements.txt
└── README.md
```

### `chatbot.py`

The main application is responsible for:

- Loading environment variables
- Connecting to OpenRouter
- Loading the resume
- Extracting resume text
- Creating system instructions
- Defining tools
- Handling tool calls
- Maintaining chat history
- Creating the Streamlit interface
- Displaying the resume

### `S_Yukktha.pdf`

The resume PDF is the primary document used by the assistant.

### `.env`

Stores the API credential and should not be committed to GitHub.

---

# 🔐 Environment Variables

The application uses environment variables instead of placing credentials directly inside the application.

The flow is:

```text
.env
 ↓
Environment Loader
 ↓
API Key
 ↓
OpenRouter Client
 ↓
LLM
```

This protects credentials from accidentally being exposed in source control.

A `.env` file should be included in `.gitignore`.

---

# 📄 Resume Processing

The resume is processed using a PDF reader.

The overall process is:

```text
S_Yukktha.pdf
      ↓
PDF Reader
      ↓
Individual Pages
      ↓
Text Extraction
      ↓
Combined Resume Text
      ↓
Resume Context
```

The application processes each page and extracts available text.

The extracted text is then used as context for the assistant.

---

# ⚡ Resume Caching

The resume-loading operation is cached using Streamlit's resource caching mechanism.

This is useful because Streamlit reruns the application when users interact with it.

Without caching:

```text
User asks question
      ↓
Application reruns
      ↓
PDF read again
      ↓
Text extracted again
```

With caching:

```text
First run
   ↓
Read PDF
   ↓
Extract text
   ↓
Cache

Next interaction
   ↓
Reuse cached resource
```

This reduces unnecessary PDF processing.

---

# 🧠 Resume Grounding

A major concept in this project is **grounding**.

The assistant is instructed to answer questions using the resume information.

Conceptually:

```text
User Question
      +
Resume Information
      ↓
     LLM
      ↓
Answer
```

For example:

```text
User:
What are Yukktha's technical skills?

        ↓

Resume Context

        ↓

LLM

        ↓

Answer based on the resume
```

The purpose is to reduce answers that are unrelated to the resume.

---

# ⚠️ Is This Full RAG?

**No.**

The current application is better described as:

> **Prompt-based document grounding**

The complete extracted resume is provided as context to the model.

### Current architecture

```text
Resume PDF
     ↓
Text Extraction
     ↓
Entire Resume Context
     ↓
System Instructions
     ↓
LLM
     ↓
Answer
```

### Traditional RAG architecture

```text
Resume
   ↓
Chunking
   ↓
Embeddings
   ↓
Vector Database
   ↓
User Query
   ↓
Relevant Chunks
   ↓
LLM
   ↓
Answer
```

For a small resume, full-document grounding can be reasonable.

For large collections of documents, a retrieval-based architecture is more scalable.

---

# 🤖 LLM Integration

The application communicates with the model through an OpenAI-compatible interface and OpenRouter.

The architecture is:

```text
Application
     ↓
OpenAI-Compatible SDK
     ↓
OpenRouter
     ↓
DeepSeek Chat
     ↓
Response
```

OpenRouter acts as the gateway between the application and the selected model.

---

# 📝 System Instructions

The assistant is given a defined role:

> **Yukktha's Resume Assistant**

The instructions establish several behaviors.

### 1. Professional behavior

The assistant should maintain a professional communication style.

### 2. Resume-based answers

The assistant should use the resume as its primary information source.

### 3. Contact requests

When a user wants to contact Yukktha, the assistant can request the contact tool.

### 4. Missing information

When requested information is unavailable in the resume, the assistant can request the missing-information tool.

---

# 🛠️ Tool Calling

Tool calling allows the LLM to request an application action instead of only generating text.

The general flow is:

```text
User
 ↓
LLM
 ↓
Tool Required?
 ├── No
 │    ↓
 │  Final Answer
 │
 └── Yes
      ↓
   Tool Call
      ↓
Application Executes Tool
      ↓
Tool Result
      ↓
LLM
      ↓
Final Answer
```

The application contains two tools:

- `contact_me`
- `record_missing_info`

---

# 📞 Contact Tool

The contact tool is designed for users who want to contact Yukktha.

Example scenario:

```text
User:
I want to contact Yukktha.
```

The model can recognize that an application action is required.

The flow becomes:

```text
Contact Request
      ↓
LLM
      ↓
Contact Tool Call
      ↓
Contact Function
      ↓
Tool Result
      ↓
LLM
      ↓
Final Response
```

### Current implementation

The current tool demonstrates the tool-calling mechanism.

It does not yet provide a complete persistent contact-management backend.

A production version could connect the tool to:

- An email service
- A database
- A contact-management API
- A notification system

---

# ❓ Missing Information Tool

The second tool handles questions for which information is not available in the resume.

Example:

```text
User:
What is Yukktha's favorite movie?
```

If that information is not present in the resume, the assistant should avoid inventing an answer.

The conceptual flow is:

```text
User Question
      ↓
LLM
      ↓
Information Not Available
      ↓
Missing Information Tool
      ↓
Record Question
```

This provides a useful feedback mechanism.

Repeated missing questions could show which information users frequently want but which is absent from the resume.

---

# 🔄 Tool Calling Flow

```text
                     User
                       │
                       ▼
                  ┌─────────┐
                  │   LLM   │
                  └────┬────┘
                       │
                 Tool required?
                  /          \
                No            Yes
                │              │
                ▼              ▼
          Final Answer      Tool Call
                               │
                       ┌───────┴────────┐
                       │                │
                       ▼                ▼
                  Contact Tool     Missing Info
                       │                │
                       └───────┬────────┘
                               ▼
                          Tool Result
                               │
                               ▼
                              LLM
                               │
                               ▼
                         Final Answer
```

---

# 🔁 Why a Tool-Calling Loop Is Needed

The model's first response may not be the final answer.

It may first request:

```text
Call contact_me
```

The application then executes the requested action.

After the tool completes, the result is sent back to the model.

The model can then produce the final natural-language response.

Therefore:

```text
LLM
 ↓
Tool Request
 ↓
Tool Execution
 ↓
Tool Result
 ↓
LLM
 ↓
Final Response
```

This is why the application supports repeated model/tool interaction until a normal response is produced.

---

# 💬 Conversation Memory

The application stores messages in Streamlit session state.

This allows the assistant to maintain context during the current session.

Example:

```text
User:
Tell me about your projects.

Assistant:
Lists projects.

User:
Which one used AI?

Assistant:
Understands that "which one" refers to the previous project discussion.
```

Without conversation history, the second question would be ambiguous.

---

# 🔄 Complete Chat Flow

```text
                 User
                  │
                  ▼
           Streamlit Chat UI
                  │
                  ▼
            Save User Message
                  │
                  ▼
       System Instructions
             +
       Resume Context
             +
        Chat History
                  │
                  ▼
             OpenRouter
                  │
                  ▼
             DeepSeek
                  │
                  ▼
          Tool Required?
            /        \
          No          Yes
          │            │
          ▼            ▼
       Answer       Tool Call
                       │
                 Execute Tool
                       │
                  Tool Result
                       │
                       ▼
                      LLM
                       │
                       ▼
                Final Response
                       │
                       ▼
                 Save Message
                       │
                       ▼
                  Show User
```

---

# 🖥️ Streamlit Interface

The application uses a two-column interface.

```text
┌───────────────────────────┬────────────────────────────────────┐
│                           │                                    │
│       📄 My Resume        │       🤖 Resume Assistant          │
│                           │                                    │
│                           │                                    │
│       PDF Viewer          │       Suggested Questions          │
│                           │                                    │
│                           │       Chat History                  │
│                           │                                    │
│                           │       Chat Input                    │
│                           │                                    │
└───────────────────────────┴────────────────────────────────────┘
```

The resume occupies approximately one-third of the interface while the chatbot occupies approximately two-thirds.

This provides a side-by-side experience:

```text
Read Resume
     +
Ask Assistant
```

---

# 📄 PDF Viewer

The application also displays the original resume inside the Streamlit interface.

The conceptual process is:

```text
PDF File
   ↓
Read Binary Data
   ↓
Base64 Encoding
   ↓
Browser-Compatible Data
   ↓
Embedded PDF Viewer
```

This allows users to see the original resume while interacting with the assistant.

---

# 💡 Suggested Questions

The interface provides example questions to guide users.

Examples include:

- Tell me about your projects.
- What are your technical skills?
- Summarize your experience.
- Generate interview questions from your resume.

These questions help users understand the purpose of the assistant and provide an easy starting point.

---

# 🧠 Current Architecture

```text
                ┌──────────────┐
                │ Resume PDF   │
                └──────┬───────┘
                       ↓
                ┌──────────────┐
                │ PDF Parser   │
                └──────┬───────┘
                       ↓
                ┌──────────────┐
                │ Resume Text  │
                └──────┬───────┘
                       ↓
                ┌───────────────┐
                │ System Prompt │
                └───────┬───────┘
                        ↓
User → Streamlit → OpenRouter → DeepSeek
                        │
                        ↓
                 Tool Decision
                  /         \
                 /           \
             Answer          Tool
                              ↓
                         Tool Result
                              ↓
                             LLM
                              ↓
                         Final Answer
```

---

# 🆚 Current System vs Full RAG

| Feature | Current Application | Full RAG |
|---|---|---|
| PDF extraction | ✅ | ✅ |
| Full resume in prompt | ✅ | ❌ |
| Chunking | ❌ | ✅ |
| Embeddings | ❌ | ✅ |
| Vector database | ❌ | ✅ |
| Semantic retrieval | ❌ | ✅ |
| Reranking | ❌ | Optional |
| Tool calling | ✅ | ✅ |
| Conversation history | ✅ | ✅ |
| Document grounding | Prompt-based | Retrieval-based |
| Citations | ❌ | Can be added |
| Large-document support | Limited | Better |
| Evaluation | Basic | Advanced |

---

# 🚀 Production RAG Upgrade

If the application grows beyond a single resume, a retrieval architecture can be introduced.

```text
Resume
  ↓
Document Parser
  ↓
Structure-Aware Chunking
  ↓
Embedding Model
  ↓
Vector Database
  ↓
User Query
  ↓
Retrieval
  ↓
Reranking
  ↓
Relevant Context
  ↓
LLM
  ↓
Grounded Answer
  ↓
Citation Validation
  ↓
Final Response
```

---

# 🔎 Hybrid Retrieval Upgrade

A more advanced architecture could combine semantic and keyword retrieval.

```text
                    User Query
                        │
              ┌─────────┴─────────┐
              │                   │
              ▼                   ▼
        Vector Search          BM25
              │                   │
              └─────────┬─────────┘
                        ▼
                       RRF
                        ↓
                   Candidate Set
                        ↓
                    Reranker
                        ↓
                 Relevant Context
                        ↓
                       LLM
```

This can improve retrieval when exact terms and semantic similarity are both important.

---

# 📚 Citation Upgrade

The current system does not provide page-level citations.

A future RAG implementation could provide:

```text
Answer
  ↓
Supporting Chunk
  ↓
Resume Page
  ↓
Citation
```

For example:

```text
Answer:
Yukktha has experience with Playwright.

Source:
Resume — Experience Section — Page 2
```

This makes the system easier to verify.

---

# 🧪 Testing Strategy

The application should be tested at several levels.

## PDF Testing

Verify:

- PDF exists
- PDF can be opened
- Pages are readable
- Text is extracted
- Empty pages are handled

## LLM Testing

Test:

- Skills questions
- Project questions
- Experience questions
- Summary questions
- Unknown questions

## Tool Testing

Test:

- Contact requests
- Missing-information requests
- Invalid tool arguments
- Unexpected tool names

## Conversation Testing

Test:

```text
First question
      ↓
Follow-up question
      ↓
Previous context retained
```

## Failure Testing

Test:

- Missing PDF
- Missing API key
- API failure
- Invalid model response
- Invalid tool arguments
- Empty model response
- Tool execution failure

---

# 📊 Evaluation Strategy

For a more production-ready version, create a **golden evaluation set**.

Example:

```text
Question
Expected Answer
Expected Resume Section
Expected Source
```

Then measure:

- Answer correctness
- Groundedness
- Citation correctness
- Unsupported claim rate
- Tool-call accuracy
- Response latency
- Failure rate

---

# 🔐 Security Considerations

Important security practices include:

### Protect API keys

Never expose API keys in source code or GitHub.

### Protect user information

Contact information should be handled securely.

### Validate tool arguments

Do not blindly trust model-generated tool arguments.

### Validate tool names

Only execute tools that are explicitly registered.

### Validate outputs

Tool responses and model outputs should be checked before being displayed or persisted.

### Access control

If the application later supports multiple resumes or users, retrieval must respect authorization boundaries.

---

# 🐛 Common PDF Path Problem

The application expects the resume file:

```text
S_Yukktha.pdf
```

If the application is started from a different directory, a relative path can fail.

The important relationship is:

```text
Application Directory
        │
        ├── chatbot.py
        │
        └── S_Yukktha.pdf
```

Keeping the PDF beside the application file is the simplest approach.

A more robust application should resolve the PDF relative to the application file instead of relying on the current terminal directory.

---

# 📈 Production Improvements

## 1. Vector Database

Add a vector database for semantic retrieval.

Possible architecture:

```text
Resume
 ↓
Chunks
 ↓
Embeddings
 ↓
Vector DB
```

---

## 2. Hybrid Search

Combine:

```text
Vector Search
+
Keyword Search
```

Then use reciprocal rank fusion or another ranking strategy.

---

## 3. Reranking

Initial retrieval could return a larger candidate set.

Then a reranker can select the strongest results.

```text
Query
 ↓
Retriever
 ↓
Top 20
 ↓
Reranker
 ↓
Top 5
 ↓
LLM
```

---

## 4. Groundedness Validation

After generation:

```text
Retrieved Context
       +
Generated Answer
       ↓
Groundedness Check
       ↓
Supported?
   /        \
 Yes        No
 ↓           ↓
Return      Reject/
Answer      Regenerate
```

---

## 5. Persistent Memory

Instead of session-only history:

```text
Streamlit Session
       ↓
Database
       ↓
Persistent Conversation
```

This would allow conversations to survive application restarts.

---

## 6. Persistent Contact Requests

A production contact tool could become:

```text
User
 ↓
LLM
 ↓
Contact Tool
 ↓
Backend
 ↓
Database / Email
 ↓
Notification
```

---

## 7. Missing Information Analytics

Missing questions can be collected and analyzed.

```text
User Questions
      ↓
Missing Questions
      ↓
Database
      ↓
Analytics
      ↓
Frequently Requested Information
```

This can help determine what information should be added to the resume.

---

# 🎯 Example User Journey

```text
User opens application
        ↓
Resume appears on left
        ↓
User asks:
"What are your technical skills?"
        ↓
Assistant uses resume context
        ↓
Answer displayed
        ↓
User asks:
"What projects have you worked on?"
        ↓
Conversation history is included
        ↓
Assistant answers
        ↓
User asks:
"I want to contact you."
        ↓
LLM requests contact tool
        ↓
Application executes tool
        ↓
Tool result returned
        ↓
Final response displayed
```

---

# 🎤 Interview Explanation

If asked:

> **Explain your Resume Assistant project.**

You can explain it like this:

> I built a Streamlit-based AI Resume Assistant that allows users to view my resume and interact with an LLM about my skills, projects, and experience. The application extracts text from the resume PDF and uses that information as grounding context for the model. I integrated the LLM through OpenRouter using an OpenAI-compatible SDK. I also implemented function calling with two tools: one for contact requests and another for recording questions when information is unavailable in the resume. The application maintains conversational history using Streamlit session state, allowing follow-up questions within the same session. The current version uses full-document prompt grounding rather than vector-based RAG, but it can be extended with chunking, embeddings, vector search, reranking, citations, and automated evaluation.

---

# ❓ Important Interview Question

### Is this a RAG application?

The best answer is:

> **The current version is not a complete vector RAG system. It uses document grounding by extracting the resume text and placing it into the model context. A full RAG implementation would chunk the document, create embeddings, store them in a vector database, retrieve relevant chunks for each query, optionally rerank them, and then provide only the relevant context to the LLM.**

This distinction is important because simply giving a document to an LLM is not the same as implementing retrieval-augmented generation.

---

# 🧠 Key Concepts Demonstrated

### LLM Integration

Connecting an application to a language model.

### Prompt Engineering

Defining the assistant's role and behavioral rules.

### Document Grounding

Providing external document information to the model.

### Tool Calling

Allowing the model to request application actions.

### Conversational Memory

Maintaining previous user and assistant messages.

### PDF Processing

Converting PDF content into usable text.

### API Gateway

Using OpenRouter between the application and model.

### Streamlit

Creating an interactive AI web application.

---

# 🔮 Future Architecture

```text
                         User
                           │
                           ▼
                    ┌────────────┐
                    │ Streamlit  │
                    └─────┬──────┘
                          │
                          ▼
                  Query Processing
                          │
                          ▼
              ┌─────────────────────┐
              │ Hybrid Retrieval    │
              │ Vector + BM25       │
              └──────────┬──────────┘
                         │
                         ▼
                        RRF
                         │
                         ▼
                     Reranker
                         │
                         ▼
                  Relevant Context
                         │
                         ▼
                        LLM
                   ┌─────┴─────┐
                   │           │
                   ▼           ▼
                Answer       Tools
                   │           │
                   ▼           ▼
               Citations   Contact/API
                   │           │
                   └─────┬─────┘
                         ▼
                  Final Response
```

---

# ⭐ Current Version Summary

```text
Streamlit
    +
PDF Processing
    +
OpenRouter
    +
DeepSeek
    +
Prompt Grounding
    +
Tool Calling
    +
Session Chat History
```

---

# 🚀 Future Version Summary

```text
Streamlit
    +
Document Processing
    +
Chunking
    +
Embeddings
    +
Vector Database
    +
Hybrid Retrieval
    +
RRF
    +
Reranking
    +
LLM
    +
Tool Calling
    +
Groundedness Validation
    +
Citations
    +
Evaluation
    +
Persistent Memory
```

---

# 🌟 Key Takeaways

The project demonstrates the progression from a simple chatbot to an AI application with document grounding and tools.

The core flow is:

```text
PDF
 ↓
Text Extraction
 ↓
Resume Context
 ↓
LLM
 ↓
Tool Decision
 ↓
Tool Execution
 ↓
Tool Result
 ↓
Final Response
```

The most important architectural concept is:

> **The LLM does not directly perform application actions. It requests a tool call, the application executes the tool, and the result is returned to the LLM.**

Another important concept is:

> **The current implementation uses prompt-based document grounding. A complete RAG implementation would retrieve only relevant document chunks instead of passing the complete document for every request.**

---

# 👩‍💻 Author

**Yukktha**

AI / ML Engineering Project

> **An interactive AI Resume Assistant demonstrating LLM integration, document grounding, conversational memory, and tool calling.**

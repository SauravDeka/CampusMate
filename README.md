# CampusMate 🎓

**AI-powered college information assistant and chatbot built with RAG and Streamlit, using college PDFs and documents for accurate, context-based answers.**

CampusMate is designed as a one-stop assistant for college information, allowing students to ask questions naturally and receive answers based on the college documents available in its knowledge base.

---

## ✨ Features

- 🤖 AI-powered college information chatbot
- 📚 Uses college PDFs and documents as its knowledge base
- 🔎 Retrieval-Augmented Generation (RAG)
- 💬 Understands follow-up questions using previous conversation context
- 🧠 Rewrites contextual follow-up questions into standalone questions for better document search
- 🔗 Maintains conversation context across multiple questions
- 🎓 Academic information
- 📝 Admission information
- 📅 Examination information
- 💰 Fees and scholarship information
- 🏠 Hostel information
- 📢 College notices and announcements
- 📄 Admin document upload
- 📚 Document library and document management
- 🗂️ Automatic document categorization
- 🔍 Semantic and keyword-based document search
- 🖨️ OCR support for scanned PDF documents
- 🧩 Supports multiple college documents
- 🚫 Avoids making up information when the answer is not available in the college documents

---

## 🛠️ Technologies Used

### Programming Language

- **Python** — Core programming language used to develop CampusMate.

### Application Framework

- **Streamlit** — Used to build the interactive web application and chatbot interface.

### AI / Generative AI

- **Google Gemini** — Used for context-based answer generation.
- **Gemini Embeddings** — Used to generate vector representations of document chunks for semantic search.

### Retrieval-Augmented Generation

- **RAG (Retrieval-Augmented Generation)** — Used to retrieve relevant information from college documents before generating an answer.
- **Semantic Search** — Used to find document chunks based on meaning.
- **Keyword Search** — Used alongside semantic search to improve document retrieval.
- **Question Rewriting** — Used to convert contextual follow-up questions into standalone questions for better retrieval.

### Document Processing

- **PDF Processing** — Used to extract content from college PDF documents.
- **OCR (Optical Character Recognition)** — Used to extract text from scanned PDF documents.
- **Document Chunking** — Used to divide extracted content into searchable sections.

### Data & Search

- **Vector Embeddings** — Used to represent document chunks for semantic retrieval.
- **Search Index** — Used to efficiently retrieve relevant document information.
- **Document Categorization** — Used to organize uploaded college documents.

### Frontend

- **HTML**
- **CSS**
- **Streamlit UI Components**

These technologies are used to create and customize the CampusMate user interface.

---

## 💬 Context-Aware Conversations

CampusMate can understand follow-up questions based on the previous conversation.

Students do not always need to repeat the complete question.

### Example

**Student:**

> What are the prerequisites for Deep Learning?

**CampusMate:**

> Linear Algebra, Probability & Statistics, and Python Programming.

**Student:**

> How many are there?

**CampusMate:**

> There are 3 prerequisites.

**Student:**

> What are they?

**CampusMate:**

> They are Linear Algebra, Probability & Statistics, and Python Programming.

CampusMate uses the previous conversation context to understand what the student is referring to and converts contextual questions into standalone questions before searching the college knowledge base.

This makes the chatbot feel more natural and conversational.

---

## 🧠 How CampusMate Works

CampusMate follows a **Retrieval-Augmented Generation (RAG)** approach.

1. College PDFs and documents are uploaded by the administrator.
2. Text is extracted from the documents.
3. OCR is used when required for scanned PDF documents.
4. The extracted content is divided into searchable chunks.
5. Documents are automatically categorized.
6. Embeddings are generated for the document chunks.
7. The embeddings are stored in a searchable index.
8. A student asks a question through the CampusMate chatbot.
9. If the question is a follow-up, previous conversation context is used to understand it.
10. The question is searched against the college knowledge base.
11. Relevant document chunks are retrieved using semantic and keyword-based search.
12. The retrieved information is provided to Gemini.
13. Gemini generates a context-based answer.
14. The answer is displayed to the student.
15. If relevant information cannot be found, CampusMate avoids inventing an answer.

---

# 🔄 CampusMate Workflow

```text
                   ┌─────────────────────┐
                   │   College Documents │
                   │     PDFs / Files    │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │     Admin Panel     │
                   │   Document Upload   │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │   Text Extraction   │
                   │   + OCR if needed   │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │    Text Chunking    │
                   │  & Categorization   │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │ Generate Embeddings │
                   │ & Build Search Index│
                   └──────────┬──────────┘
                              │
                              │
               ┌──────────────▼──────────────┐
               │       Student Question      │
               └──────────────┬──────────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │ Context / Follow-up │
                   │    Understanding    │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │  Question Rewriting │
                   │   When Necessary    │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │   Document Search   │
                   │ Semantic + Keyword  │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │ Relevant Document   │
                   │       Chunks        │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │      Gemini AI      │
                   │   Answer Generation │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │ Context-Based Answer│
                   │      to Student     │
                   └─────────────────────┘

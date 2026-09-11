\# CampusMate 🎓



AI-powered college information assistant and chatbot built with RAG and Streamlit, using college PDFs and documents for accurate, context-based answers.



CampusMate is designed as a one-stop assistant for college information, allowing students to ask questions naturally and receive answers based on the college documents available in its knowledge base.



\---



\## ✨ Features



\- 🤖 AI-powered college information chatbot

\- 📚 Uses college PDFs and documents as its knowledge base

\- 🔎 Retrieval-Augmented Generation (RAG)

\- 💬 Understands follow-up questions using previous conversation context

\- 🧠 Rewrites contextual follow-up questions into standalone questions for better document search

\- 🔗 Maintains conversation context across multiple questions

\- 🎓 Academic information

\- 📝 Admission information

\- 📅 Examination information

\- 💰 Fees and scholarship information

\- 🏠 Hostel information

\- 📢 College notices and announcements

\- 📄 Admin document upload

\- 📚 Document library and document management

\- 🗂️ Automatic document categorization

\- 🔍 Semantic and keyword-based document search

\- 🖨️ OCR support for scanned PDF documents

\- 🧩 Supports multiple college documents

\- 🚫 Avoids making up information when the answer is not available in the college documents



\---



\## 💬 Context-Aware Conversations



CampusMate can understand follow-up questions based on the previous conversation.



Students do not always need to repeat the complete question.



\### Example



\*\*Student:\*\*



> What are the prerequisites for Deep Learning?



\*\*CampusMate:\*\*



> Linear Algebra, Probability \& Statistics, and Python Programming.



\*\*Student:\*\*



> How many are there?



\*\*CampusMate:\*\*



> There are 3 prerequisites.



\*\*Student:\*\*



> What are they?



\*\*CampusMate:\*\*



> They are Linear Algebra, Probability \& Statistics, and Python Programming.



CampusMate uses the previous conversation context to understand what the student is referring to and converts contextual questions into standalone questions before searching the college knowledge base.



This makes the chatbot feel more natural and conversational.



\---



\## 🧠 How CampusMate Works



CampusMate follows a Retrieval-Augmented Generation (RAG) approach.



1\. College PDFs and documents are uploaded by the administrator.

2\. Text is extracted from the documents.

3\. OCR is used when required for scanned PDF documents.

4\. The extracted content is divided into searchable chunks.

5\. Documents are automatically categorized.

6\. Embeddings are generated for the document chunks.

7\. The embeddings are stored in a searchable index.

8\. A student asks a question through the CampusMate chatbot.

9\. If the question is a follow-up, previous conversation context is used to understand it.

10\. The question is searched against the college knowledge base.

11\. Relevant document chunks are retrieved using semantic and keyword-based search.

12\. The retrieved information is provided to Gemini.

13\. Gemini generates a context-based answer.

14\. The answer is displayed to the student.

15\. If relevant information cannot be found, CampusMate avoids inventing an answer.



\---



\# 🔄 CampusMate Workflow



```text

&#x20;                   ┌─────────────────────┐

&#x20;                   │   College Documents │

&#x20;                   │   PDFs / Files      │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │    Admin Panel      │

&#x20;                   │   Document Upload    │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │   Text Extraction   │

&#x20;                   │   + OCR if needed   │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │   Text Chunking     │

&#x20;                   │ \& Categorization    │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │ Generate Embeddings │

&#x20;                   │ \& Build Search Index│

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              │

&#x20;                ┌─────────────▼─────────────┐

&#x20;                │      Student Question     │

&#x20;                └─────────────┬─────────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │ Context / Follow-up │

&#x20;                   │    Understanding     │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │  Question Rewriting │

&#x20;                   │   When Necessary    │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │   Document Search   │

&#x20;                   │ Semantic + Keyword  │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │ Relevant Document   │

&#x20;                   │      Chunks         │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │     Gemini AI       │

&#x20;                   │  Answer Generation  │

&#x20;                   └──────────┬──────────┘

&#x20;                              │

&#x20;                              ▼

&#x20;                   ┌─────────────────────┐

&#x20;                   │ Context-Based Answer│

&#x20;                   │      to Student     │

&#x20;                   └─────────────────────┘


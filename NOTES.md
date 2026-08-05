# NOTES

## Architecture

A layered architecture was selected to separate responsibilities.

- API layer handles HTTP requests.
- Services contain business logic.
- Scrubber performs document processing independently from FastAPI.
- Models define PostgreSQL tables.
- Schemas validate API requests and responses.

This separation improves maintainability and allows the scrubbing engine to be reused independently.

---

## Database Design

PostgreSQL was selected because it is the assignment requirement and provides strong relational support.

Three tables are used:

- Documents
- Analyses
- Chat Messages

This keeps scrubbed documents, AI analyses, and chat history separated while maintaining relationships using foreign keys.

---

## API Design

Three endpoints were implemented.

POST /scrub

Processes every document inside a folder and stores the scrubbed output.

POST /analyze/{document_id}

Analyzes a previously stored scrubbed document.

POST /chat/{document_id}

Allows grounded follow-up questions using the scrubbed document and previous conversation history.

---

## LLM Choice

Groq was selected because it provides a fast free API suitable for financial document analysis.

---

## Prompt Design

The system prompt instructs the model to:

- only analyze scrubbed information
- summarize spending
- identify categories
- provide budgeting observations
- avoid fabricating information

---

## Hallucination Mitigation

Only scrubbed documents stored in PostgreSQL are sent to the model.

The model is instructed to answer only using the provided context.

Conversation history is stored and reused to maintain context while remaining grounded.

---

## Future Improvements

- OCR support for scanned PDFs
- Additional international financial identifiers
- Better spending visualizations
- User authentication
- File upload support
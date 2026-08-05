import os
import uuid

from groq import Groq
from dotenv import load_dotenv

from app.models.document import Document
from app.models.chat_message import ChatMessage

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def chat_with_document(db, document_id, user_message):
    # Fetch the scrubbed document
    document = (
        db.query(Document)
        .filter(Document.id == document_id)
        .first()
    )

    if not document:
        raise Exception("Document not found.")

    # Fetch previous chat history
    history = (
        db.query(ChatMessage)
        .filter(ChatMessage.document_id == document_id)
        .order_by(ChatMessage.created_at)
        .all()
    )

    messages = [
        {
            "role": "system",
            "content": (
                "You are a financial assistant. "
                "Answer ONLY using the financial document below.\n\n"
                f"{document.scrubbed_text}"
            )
        }
    ]

    # Add previous conversation
    for msg in history:
        messages.append(
            {
                "role": msg.role,
                "content": msg.content
            }
        )

    # Add current question
    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    assistant_reply = response.choices[0].message.content

    # Save user's message
    db.add(
        ChatMessage(
            id=uuid.uuid4(),
            document_id=document_id,
            role="user",
            content=user_message
        )
    )

    # Save assistant's reply
    db.add(
        ChatMessage(
            id=uuid.uuid4(),
            document_id=document_id,
            role="assistant",
            content=assistant_reply
        )
    )

    db.commit()

    return assistant_reply
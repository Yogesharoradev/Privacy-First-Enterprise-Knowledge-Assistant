from google import genai
from google.genai import types

from app.core.config import settings


client = genai.Client(api_key=settings.GEMINI_API_KEY)

response = client.models.embed_content(
    model=settings.EMBEDDING_MODEL,
    contents="Employee can request annual leave through the HR portal.",
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT",
        output_dimensionality=settings.EMBEDDING_DIMENSION,
    ),
)

embedding = response.embeddings[0].values

print("Embedding dimensions:", len(embedding))
print("First 5 values:", embedding[:5])
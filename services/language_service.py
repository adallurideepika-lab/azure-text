from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient
import config

_client = None


def get_client():
    global _client
    if _client is None:
        _client = TextAnalyticsClient(
            endpoint=config.AZURE_LANGUAGE_ENDPOINT,
            credential=AzureKeyCredential(config.AZURE_LANGUAGE_KEY),
        )
    return _client


def detect_language(text: str) -> dict:
    client = get_client()
    result = client.detect_language(documents=[text])[0]
    if result.is_error:
        raise RuntimeError(result.error.message)
    lang = result.primary_language
    return {
        "language": lang.name,
        "iso6391_code": lang.iso6391_name,
        "confidence_score": lang.confidence_score,
    }


def redact_pii(text: str) -> dict:
    client = get_client()
    result = client.recognize_pii_entities(documents=[text])[0]
    if result.is_error:
        raise RuntimeError(result.error.message)
    return {
        "redacted_text": result.redacted_text,
        "entities": [
            {
                "text": e.text,
                "category": e.category,
                "confidence_score": round(e.confidence_score, 2),
            }
            for e in result.entities
        ],
    }


def summarize_text(text: str) -> dict:
    client = get_client()
    poller = client.begin_abstract_summary(documents=[text])
    results = poller.result()
    for doc in results:
        if doc.kind == "AbstractiveSummarization":
            return {"summaries": [s.text for s in doc.summaries]}
        elif doc.is_error:
            raise RuntimeError(doc.error.message)
    return {"summaries": []}
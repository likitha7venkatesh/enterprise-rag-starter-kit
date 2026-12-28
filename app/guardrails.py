import re


def redact_pii(text: str) -> str:
  text = re.sub(
      r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b", "[EMAIL]", text
  )
  text = re.sub(r"\+?\d[\d\s\-]{7,15}\d", "[PHONE]", text)
  text = re.sub(r"\b\d{6,8}-\d{4}\b", "[PERSONAL_ID]", text)
  return text

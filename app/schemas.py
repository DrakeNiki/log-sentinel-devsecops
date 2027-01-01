from pydantic import BaseModel


class LogEntry(BaseModel):
    timestamp: str
    level: str
    source: str
    message: str
    ip_address: str | None = None
from pydantic import BaseModel

class ParseOptions(BaseModel):
    supplier: str
    language: str = "pt-BR"
    detect_tables: bool = True
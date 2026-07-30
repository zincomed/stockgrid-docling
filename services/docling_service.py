import asyncio

from docling.document_converter import DocumentConverter


class DoclingService:

    def __init__(self):
        self.converter = DocumentConverter()

    async def parse(self, file_path: str):
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(None, self.converter.convert, file_path)
        return result.document.export_to_dict()

import asyncio

import pymupdf4llm


class PDFService:

    async def parse(self, file_path: str) -> dict:
        loop = asyncio.get_event_loop()
        md_text = await loop.run_in_executor(None, pymupdf4llm.to_markdown, file_path)
        return {"markdown": md_text}

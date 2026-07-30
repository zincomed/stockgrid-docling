from fastapi import FastAPI

from api.routes import parser

app = FastAPI(
    title="StockGrid AI",
    version="1.0.0"
)

app.include_router(parser.router)
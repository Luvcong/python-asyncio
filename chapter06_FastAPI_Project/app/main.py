from fastapi import FastAPI, Request
from typing import Optional
from fastapi.responses import HTMLResponse
from pathlib import Path
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager
from app.models import mongodb
from app.models.book import BookModel
from app.book_scraper import NaverBookScraper

BASE_DIR = Path(__file__).resolve().parent

@asynccontextmanager
async def lifespan(app: FastAPI):
    mongodb.connect()     # startup
    yield
    mongodb.close()       # shutdown

app = FastAPI(lifespan=lifespan)
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

@app.get('/', response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse('index.html', {'request': request, 'title': 'BookBook2'})

@app.get('/search', response_class=HTMLResponse)
async def search_result(request: Request):
    # 쿼리에서 검색어 추출
    keyword = request.query_params.get('q')
    if not keyword :
        context = {'request': request}
        return templates.TemplateResponse('index.html', context=context)
    if await mongodb.engine.find_one(BookModel, BookModel.keyword == keyword) :
        books = await mongodb.engine.find(BookModel, BookModel.keyword == keyword)
        context = {'request' : request, 'keyword' : keyword, 'books' : books}
        return templates.TemplateResponse('index.html', context=context)
    
    naver_book_scraper = NaverBookScraper()
    books = await naver_book_scraper.search(keyword, 10)
    book_models = []
    for book in books :
        book_model = BookModel(
            keyword = keyword,
            publisher = book['publisher'],
            price  = book.get('discount', 0),
            image = book['image']
        )
        book_models.append(book_model)
    await mongodb.engine.save_all(book_models)
    context = {'request' : request, 'keyword' : keyword, 'books' : books}
    return templates.TemplateResponse('index.html', context=context)
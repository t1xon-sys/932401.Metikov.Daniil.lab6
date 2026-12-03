# Лабораторная работа №6, вариант 1 

## Цель работы
Освоить запуск серверного приложения, работу с модулями и создание простого
HTTP-сервера, а также превратить статический сайт в PWA — устанавливаемое
приложение с офлайн-режимом.

## Запуск

```bash
pip install -r requirements.txt
python main.py                 
```

Открыть: http: ссылку указанную в терминале 



## Проверка

| Запрос | Ответ |
|---|---|
| `GET /api/greet/Daniil` | 200 `{"message":"Hello, Daniil!","timestamp":"...","lang":"en"}` |
| `GET /api/greet/Daniil?lang=ru` | 200 `{"message":"Привет, Daniil!", ... "lang":"ru"}` |
| `GET /api/greet/Dan!@` | 400 `{"error":"Invalid name"}` |
| `GET /api/greet/` | 400 `{"error":"Invalid name"}` |
| `GET /abc` | 404 `{"error":"Not found"}` |
| `GET /api/status` | 200 `{"status":"ok","timestamp":"..."}` |

Офлайн Режим:  Network → Offline → обновить страницу — / и /about открываются из кеша,
API отвечает 503 `{"error":"Offline: API недоступно"}`.


## Express → FastAPI

| Express | FastAPI |
|---|---|
| `npm init`, `npm i express` | `pip install fastapi uvicorn`, `requirements.txt` |
| `app.get('/about', ...)` | `@app.get("/about")` |
| `req.params.name` (`/api/greet/:name`) | аргумент функции `name` (`/api/greet/{name}`) |
| `req.query.lang` | аргумент `lang: str = "en"` |
| `res.status(400).json({...})` | `JSONResponse(status_code=400, content={...})` |
| `app.use((req,res,next) => ...)` | `@app.middleware("http")` |
| `express.static('public')` | `app.mount("/", StaticFiles(directory="public"))` |
| `app.use((req,res) => res.status(404)...)` | `@app.exception_handler(StarletteHTTPException)` |
| `app.listen(3000)` | `uvicorn.run(app, port=3000)` |

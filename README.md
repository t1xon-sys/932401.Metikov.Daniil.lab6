# Лабораторная работа №6, вариант 1 — FastAPI + PWA

## Запуск

```bash
python -m venv venv
venv\Scripts\activate          # Windows  (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
python main.py                 # или: uvicorn main:app --reload --port 3000
```

Открыть: http://localhost:3000 (именно localhost: service worker работает только на localhost или по HTTPS).
Автодокументация API: http://localhost:3000/docs

## Структура

```
lab6-fastapi/
├── main.py            # сервер: маршруты, валидация, 404, логирование, статика
├── requirements.txt   # зависимости (аналог package.json)
└── public/            # статика (аналог express.static('public'))
    ├── index.html     # главная: форма запроса к API
    ├── about.html     # о себе
    ├── style.css
    ├── app.js         # регистрация service worker + fetch к API
    ├── manifest.json  # манифест PWA
    ├── sw.js          # service worker: кеш статики, офлайн
    └── icons/         # иконки 192 и 512
```

## Проверка

| Запрос | Ответ |
|---|---|
| `GET /api/greet/Daniil` | 200 `{"message":"Hello, Daniil!","timestamp":"...","lang":"en"}` |
| `GET /api/greet/Daniil?lang=ru` | 200 `{"message":"Привет, Daniil!", ... "lang":"ru"}` |
| `GET /api/greet/Dan!@` | 400 `{"error":"Invalid name"}` |
| `GET /api/greet/` | 400 `{"error":"Invalid name"}` |
| `GET /abc` | 404 `{"error":"Not found"}` |
| `GET /api/status` | 200 `{"status":"ok","timestamp":"..."}` |

Офлайн: DevTools → Application → Service Workers (должен быть activated),
затем Network → Offline → обновить страницу — / и /about открываются из кеша,
API отвечает 503 `{"error":"Offline: API недоступно"}`.
Установка: значок «Установить приложение» в адресной строке Chrome/Edge.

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

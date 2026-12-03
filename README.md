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



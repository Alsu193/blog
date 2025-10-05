# дз

Блог на FastAPI:  
- CRUD для пользователей и постов  
- HTML-страницы (главная, просмотр, создание, редактирование)  
- Хранение данных в памяти, сохранение/загрузка в data.json  


## Установка и запуск

### 1. Создать виртуальное окружение и установить зависимости

Linux / Mac:

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

Windows:

python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

### 2. Запустить сервер

uvicorn main:app --reload

## 3. Открыть в браузере

Главная страница: http://127.0.0.1:8000/

Документация: http://127.0.0.1:8000/docs


## Примеры запросов (HTTPie)


* Создать пользователя

http POST http://127.0.0.1:8000/api/users email=alice@example.com login=alya password=abcd
* Получить список пользователей

http GET http://127.0.0.1:8000/api/users
* Получить одного пользователя

http GET http://127.0.0.1:8000/api/users/1
* Обновить пользователя

http PUT http://127.0.0.1:8000/api/users/1 email=alice2@example.com login=alice2
* Удалить пользователя

http DELETE http://127.0.0.1:8000/api/users/1


### Посты

* Создать пост

http POST http://127.0.0.1:8000/api/posts authorId=1 title="Мой пост" content="тест :)"
* Список постов

http GET http://127.0.0.1:8000/api/posts
* Получить один пост

http GET http://127.0.0.1:8000/api/posts/1
* Обновить пост

http PUT http://127.0.0.1:8000/api/posts/1 title="Новый заголовок" content="Обновлённое содержимое"
* Удалить пост

http DELETE http://127.0.0.1:8000/api/posts/1


### Прочее

* Сохранить данные в файл

http POST http://127.0.0.1:8000/admin/save
* Загрузить данные из файла

http POST http://127.0.0.1:8000/admin/load


## HTML-страницы

* / — главная страница с постами
* /posts/{post_id} — просмотр одного поста
* /posts/create — создание поста через форму
* /posts/{post_id}/edit — редактирование поста через форму

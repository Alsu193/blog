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

<img width="1920" height="432" alt="2025-10-05_06-20-19" src="https://github.com/user-attachments/assets/a07fd52d-5352-4735-87bf-749e37f80a1e" />
<img width="905" height="398" alt="2025-10-05_06-37-31" src="https://github.com/user-attachments/assets/e30445fd-8bdf-4754-b57f-fc5afd83026c" />
<img width="794" height="264" alt="2025-10-05_07-03-09" src="https://github.com/user-attachments/assets/43d0a740-f7b2-4a06-b907-ae009257ec24" />
<img width="755" height="308" alt="2025-10-05_07-04-12" src="https://github.com/user-attachments/assets/1e6a3fd3-fb22-486d-9a0a-d70c8b09f9ec" />
<img width="821" height="310" alt="2025-10-05_07-05-14" src="https://github.com/user-attachments/assets/ccfa4618-bafb-4934-aa9e-ef518050e2bb" />
<img width="1205" height="455" alt="2025-10-05_06-50-31" src="https://github.com/user-attachments/assets/d3f571af-9b24-4330-9273-bd0a4eb257a2" />
<img width="1920" height="1030" alt="2025-10-05_06-52-14" src="https://github.com/user-attachments/assets/3143ff07-48ed-42c3-a286-1ce0a71ecdf8" />
<img width="1168" height="463" alt="2025-10-05_06-59-48" src="https://github.com/user-attachments/assets/e52ec569-892f-4b86-9b21-a66fb04de7c4" />
<img width="1178" height="487" alt="2025-10-05_07-01-26" src="https://github.com/user-attachments/assets/0ec2fa98-cf5e-48e5-9790-92e7ba23fddf" />
<img width="1021" height="431" alt="2025-10-05_07-02-20" src="https://github.com/user-attachments/assets/6ca112d5-1c92-4b79-8bc2-f06b7d685fd8" />

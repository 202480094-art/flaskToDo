# [flaskToDo✅](https://dogukanurker.com/flasktodo)

Simple todo app built with Flask.
<br/>
[Contact](mailto:dogukanurker@icloud.com)<br/>
[Dogukan Urker](https://dogukanurker.com)
### [Demo Video 📺](https://youtu.be/GmPeXhBiihI)
|              Desktop               |              Mobile               |
| :--------------------------------: | :-------------------------------: |
| ![appDesktop](/images/desktop.png) | ![appMobile](/images/mobile.jpeg) |

## Requirements 📦

- Flask
- Flaskwebgui <sub><sup>(if you run desktop.py)</sup></sub>

## Installation ⬇️

download source code from Github 💾
`git clone https://github.com/DogukanUrker/flaskToDo.git`

go to directory 📁
`cd flaskToDo`

install requirements.txt 🔽
`pip install -r requirements.txt`

it's ready to run 🎉
`python app.py`
or
`python desktop.py`
for run flaskToDo as a desktop app 💯

### Contributors 💕

<a href="https://github.com/dogukanurker"><img src="https://avatars.githubusercontent.com/u/62756402" title="ngryman" width="80" height="80"></a>

### Support 💰

<a href="https://dogukanurker.com/donate" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/arial-red.png" alt="Buy Me A Coffee" style="height: 60px !important;width: 217px !important;" ></a>


-----------------------Vale updated info------------------------------------------------------

# Flask ToDo REST API Enhancement

## Project Overview
This project is a Flask-based ToDo application enhanced with a REST API that supports full CRUD operations (Create, Read, Update, Delete).

## Original Project
Simple Flask ToDo app using SQLite and HTML interface.

## New Feature Added
REST API was added so users can manage todos using JSON requests.

## API Endpoints

### GET all todos
GET /api/todos

### GET single todo
GET /api/todos/<id>

### POST create todo
POST /api/todos

### PUT update todo
PUT /api/todos/<id>

### DELETE todo
DELETE /api/todos/<id>

## Tools Used
- Flask
- SQLite
- Flasgger (Swagger UI)
- Pytest
- Git & GitHub

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run app:
   python app.py

3. Open:
   http://127.0.0.1:5000
   http://127.0.0.1:5000/apidocs

## Testing
Run tests using:
pytest -v
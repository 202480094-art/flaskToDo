from flasgger import Swagger
import socket
import sqlite3
import secrets
import dbChecker
from datetime import datetime
from flask import Flask, render_template, redirect, jsonify, request

app = Flask(__name__)
Swagger(app)
app.secret_key = secrets.token_urlsafe(32)


def currentDate():
    return datetime.now().strftime("%d.%m.%y")


def currentTime():
    return datetime.now().strftime("%H:%M")


@app.route("/")
def index():
    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()
    cursor.execute("select * from todos")
    todos = cursor.fetchall()
    return render_template("/index.html", todos=todos)


@app.route("/add/<todo>")
def add(todo):
    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()
    cursor.execute(
        f'insert into todos(todo,date,time) values("{todo}","{currentDate()}","{currentTime()}")'
    )
    connection.commit()
    return redirect("/")


@app.route("/check/<int:id>")
def check(id):
    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()
    cursor.execute(f'update todos set status = "True" where id = {id}')
    cursor.execute(f'update todos set editDate = "{currentDate()}" where id = {id}')
    cursor.execute(f'update todos set editTime = "{currentTime()}" where id = {id}')
    connection.commit()
    return redirect("/")


@app.route("/uncheck/<int:id>")
def uncheck(id):
    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()
    cursor.execute(f'update todos set status = "False" where id = {id}')
    connection.commit()
    return redirect("/")


@app.route("/edit/<int:id>/<todo>")
def edit(id, todo):
    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()
    cursor.execute(f'update todos set todo = "{todo}" where id = {id}')
    connection.commit()
    return redirect("/")


@app.route("/delete/<int:id>")
def delete(id):
    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()
    cursor.execute(f"delete from todos where id = {id}")
    cursor.execute(f"update sqlite_sequence set seq = seq-1")
    connection.commit()
    return redirect("/")

# =========================
# REST API ROUTES
# =========================

@app.route("/api/todos", methods=["GET"])
def get_todos():
    """
    Get all todos
    ---
    responses:
      200:
        description: List of todos
    """
    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM todos")
    todos = cursor.fetchall()

    todo_list = []

    for todo in todos:
        todo_list.append({
            "id": todo[0],
            "todo": todo[1],
            "date": todo[2],
            "time": todo[3],
            "status": todo[4],
            "editDate": todo[5],
            "editTime": todo[6]
        })

    return jsonify(todo_list), 200


@app.route("/api/todos/<int:id>", methods=["GET"])
def get_single_todo(id):
    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()

    cursor.execute(f"SELECT * FROM todos WHERE id = {id}")
    todo = cursor.fetchone()

    if not todo:
        return jsonify({"error": "Todo not found"}), 404

    todo_data = {
    "id": todo[0],
    "todo": todo[1],
    "date": todo[2],
    "time": todo[3],
    "status": todo[4],
    "editDate": todo[5],
    "editTime": todo[6]
}

    return jsonify(todo_data), 200


@app.route("/api/todos", methods=["POST"])
def create_todo():
    data = request.get_json()

    if not data or not data.get("todo"):
        return jsonify({"error": "Todo text is required"}), 400

    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()

    cursor.execute(
        f'INSERT INTO todos(todo, date, time, status) VALUES("{data["todo"]}", "{currentDate()}", "{currentTime()}", "False")'
    )

    connection.commit()

    new_id = cursor.lastrowid

    return jsonify({
        "message": "Todo created successfully",
        "id": new_id
    }), 201


@app.route("/api/todos/<int:id>", methods=["PUT"])
def update_todo(id):
    data = request.get_json()

    if not data or not data.get("todo"):
        return jsonify({"error": "Todo text is required"}), 400

    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()

    cursor.execute(f"SELECT * FROM todos WHERE id = {id}")
    existing = cursor.fetchone()

    if not existing:
        return jsonify({"error": "Todo not found"}), 404

    cursor.execute(
        f'UPDATE todos SET todo = "{data["todo"]}", editDate = "{currentDate()}", editTime = "{currentTime()}" WHERE id = {id}'
    )

    connection.commit()

    return jsonify({
        "message": "Todo updated successfully"
    }), 200


@app.route("/api/todos/<int:id>", methods=["DELETE"])
def delete_todo_api(id):
    connection = sqlite3.connect("todos.db")
    cursor = connection.cursor()

    cursor.execute(f"SELECT * FROM todos WHERE id = {id}")
    existing = cursor.fetchone()

    if not existing:
        return jsonify({"error": "Todo not found"}), 404

    cursor.execute(f"DELETE FROM todos WHERE id = {id}")

    connection.commit()

    return jsonify({
        "message": "Todo deleted successfully"
    }), 200
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(
        debug=True,
        host=socket.gethostbyname(socket.gethostname()),
    )

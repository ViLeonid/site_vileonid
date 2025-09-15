from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    person = {
        "name": "Леонид",
        "surname":"Вихров",
        "age": 15,
        "email": "pshmixel@gmail.com",
        "bio": "Я ученик 10-х математических классов школы Силаэдр. "
               "В свободное время готовлюсь к олимпиадам и играю на гитаре."
    }
    return render_template("index.html", person=person)

@app.route('/projects')
def projects():
    project_list = [
        {
            "title": "Робот-мерчендайзер",
            "command": "Вихров Леонид, Володин Александр, Фёдорова Евгения",
            "description": "Робот для участия в соревнованиях, который расставляет блоки в зависимости от их высоты и цвета.",
            "link": "robot",
            "image":"/static/project1.png"
        },
        {
            "title": "Shutan - игра на Unity",
            "command": "Папазов Владимир, Вихров Леонид",
            "description": "Компьютерная игра шутер написанная на Unity",
            "link": "shutan",
            "image": "/static/project2.png"
        }
    ]
    return render_template("myprojects.html", projects=project_list)

if __name__ == '__main__':
    app.run(debug=True)

#Импорт
from tkinter.messagebox import QUESTION

from flask import Flask, render_template, request, redirect, session,url_for


app = Flask(__name__)
app.secret_key = "@69809345_55uur5223"
QUESTIONS = [
    {
        "question": "Какая наука занимается изменениями климата?",
        "options": ["Палеоклиматология","Метеорология","Гляциология"],
        "answer": 0
    },
    {
        "question": "Всего 2,1% воды на нашей планете является питьевой, 69% из них содержится в ледниках. Ледники есть практически на всех континентах, кроме одного. Что это за континент?",
        "options": ["Эквадоp", "Австралия", "Aфрика"],
        "answer": 1
    },
    {
        "question": " Какой из методов учёные используют, чтобы выяснить, какой был климат на Земле сотни тысяч лет назад?",
        "options": ["Изучение годовых колец деревьев", "Изучение пузырьков воздуха в антарктических льдах", "Изучение данных метеорологических наблюдений"],
        "answer": 1
    },
    {
        "question": " От чего нашу планету защищает озоновый слой?",
        "options": ["Потери тепла", "Космических тел", "Переохлаждения","Солнечного излучения - ультрафиолета"],
        "answer": 3
    },
    {
        "question": " Как называется инструмент, измеряющий скорость ветра?",
        "options": ["Барометр", "Ветродуй", "Анемометр"],
        "answer": 2
    }
]
def result_calculate(size, lights, device):
    #Переменные для энергозатратности приборов
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5
    return size * home_coef + lights * light_coef + device * devices_coef

#Первая страница
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/home')
def home():
    return render_template('home.html')

#Вторая страница
@app.route('/<size>')
def lights(size):
    return render_template(
                            'lights.html',
                            size=size
                           )

#Третья страница
@app.route('/<size>/<lights>')
def electronics(size, lights):
    return render_template(
                            'electronics.html',
                            size = size,
                            lights = lights
                           )

#Расчет
@app.route('/<size>/<lights>/<device>')
def end(size, lights, device):
    return render_template('end.html',
                            result=result_calculate(int(size),
                                                    int(lights),
                                                    int(device)
                                                    )
                        )
#Форма
@app.route('/form')
def form():
    return render_template('form.html')
@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if 'score' not in session or 'index' not in session:
        session['score'] = 0
        session['index'] = 0

    if request.method == 'POST':
        selected = int(request.form.get('answer'))
        current_index = session['index']

        if selected == QUESTIONS[current_index]['answer']:
            session['score'] += 1
            session['index'] += 1
            return redirect(url_for('quiz'))

    index = session['index']
    if index < len(QUESTIONS):
        q_data = QUESTIONS[index]
        return render_template('quiz.html',
                               question=q_data['question'],
                               options=q_data['options'])
    else:
        score = session['score']
        total = len(QUESTIONS)
        session.clear()
        return render_template('result.html', score=score, total=total)

#Результаты формы
@app.route('/submit', methods=['POST'])
def submit_form():
    #Создай переменные для сбора информации
    name = request.form['name']
    email = request.form['email']
    address = request.form['address']
    date = request.form['date']

    # здесь вы можете сохранить данные или отправить их по электронной почте
    return render_template('form_result.html',
                           #Помести переменные
                           name=name,
                           email=email,
                           address=address,
                           date=date
                           )

app.run(debug=True)
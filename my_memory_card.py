#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QRadioButton, QGroupBox, QButtonGroup
from random import shuffle, randint

class Question():
    def __init__(self, n_question, r_answer, wrong1, wrong2, wrong3):
        self.n_question = n_question
        self.r_answer = r_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3
        
questions_list = []
questions_list.append(Question("Выбери перевод слова 'переменная'", 'variable', 'changing', 'variation', 'variant'))
questions_list.append(Question("Государственный язык бразилии", "Португальский", "Бразильский", "Испанский", "Английский"))
questions_list.append(Question("Какого цвета нет на флаге России", "Зелёный", "Белый", "Синий", "Красный"))
questions_list.append(Question("Как назывался особый головной убор, который носили фараоны в Древнем Египте", "Немес", "Корона", "Убрус", "Картуз"))
questions_list.append(Question("Какое из этих растений — плотоядное", "Росянка", "Володушка", "Мытник", "Астрагал"))
questions_list.append(Question("Как называли строителя в старину", "Зодчий", "Бортник", "Кормчий", "Бондарь"))
questions_list.append(Question("Какого цвета трава летом", "Зелёного", "Жёлтого", "Голубого", "Красного"))
questions_list.append(Question("У какого животного самые большие глаза относительно тела", "У долгопята", "У лемура", "У летучей мыши", "У тупайи"))
questions_list.append(Question("Какая пряность по форме напоминает звёздочку", "Бадьян", "Майоран", "Гвоздика", "Кардамон"))
questions_list.append(Question("Что в японском ресторане называется «осибори»", "Влажное полотенце", " Соевый соус", "Тарелка для суши", "Палочки для еды"))
questions_list.append(Question("Какие огурцы сажал на брезентовом поле герой одноимённой песни", "Алюминиевые", "Медные", "Оловянные", "Железные"))
questions_list.append(Question("Продолжите пословицу: «Знает кошка…»", "«Чье мясо съела»", "«Где собака зарыта»", "«Да мыши не знают»", "«Почем фунт лиха»"))
questions_list.append(Question("С какой головой изображается индуистский бог Ганеша", "Слона", "Обезьяны", "Коровы", "Собаки"))


app = QApplication([])
window = QWidget()
window.setWindowTitle("Memory Card")
question = QLabel("Какой национальности не существует?")
group = QGroupBox("Варианты ответов")
answer = QPushButton("Ответить")
RadioGroup = QButtonGroup()
answer1 = QRadioButton("Энцы")
answer2 = QRadioButton("Смурфы")
answer3 = QRadioButton("Чулымцы")
answer4 = QRadioButton("Алеуты")
RadioGroup.addButton(answer1)
RadioGroup.addButton(answer2)
RadioGroup.addButton(answer3)
RadioGroup.addButton(answer4)
layout1 = QVBoxLayout()
layout2 = QVBoxLayout()
layout3 = QHBoxLayout()
layout1.addWidget(answer1)
layout1.addWidget(answer2)
layout2.addWidget(answer3)
layout2.addWidget(answer4)
layout3.addLayout(layout1)
layout3.addLayout(layout2)
group.setLayout(layout3)
layout4 = QHBoxLayout()
layout5 = QHBoxLayout()
layout6 = QHBoxLayout()
layout4.addWidget(question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
layout5.addWidget(group)

resoult = QGroupBox("Результат теста")
resoults1 = QLabel("Правильно/Неправильно")
resoults2 = QLabel("Правильный ответ")
r_layout1 = QVBoxLayout()
r_layout1.addWidget(resoults1, alignment=(Qt.AlignLeft | Qt.AlignTop))
r_layout1.addWidget(resoults2, alignment=Qt.AlignCenter, stretch=2)
resoult.setLayout(r_layout1)
layout5.addWidget(resoult)

resoult.hide()
layout6.addStretch(1)
layout6.addWidget(answer, stretch=2)
layout6.addStretch(1)
layout7 = QVBoxLayout()
layout7.addLayout(layout4, stretch=2)
layout7.addLayout(layout5, stretch=8)
layout7.addStretch(1)
layout7.addLayout(layout6, stretch=2)
layout7.addStretch(1)
layout7.setSpacing(5)
window.setLayout(layout7)

answers = [answer1, answer2, answer3, answer4]

def show_resoult():
    group.hide()
    resoult.show()
    answer.setText("Следующий вопрос")

def show_question():
    group.show()
    resoult.hide()
    answer.setText("Ответить")
    RadioGroup.setExclusive(False)
    answer1.setChecked(False)
    answer2.setChecked(False)
    answer3.setChecked(False)
    answer4.setChecked(False)
    RadioGroup.setExclusive(True)

'''def start_test():
    if "Ответить" == answer.text():
        show_resoult()
    else:
        show_question()'''


def ask(q:Question):
    shuffle(answers)
    answers[0].setText(q.r_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    question.setText(q.n_question)
    resoults2.setText(q.r_answer)
    show_question()

def show_correct(res):
    resoults1.setText(res)
    show_resoult()

def check_answer():
    if answers[0].isChecked():
        show_correct("Правильно")
        window.score  += 1
        print("Статистика\n-Всего вопросов: ", window.total, "\n-Правильных ответов:", window.score)
        print("Рейтинг:", window.score/window.total*100, "%")
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct("Неправильно")
            print("Рейтинг:", window.score/window.total*100, "%")

def next_question():
    window.total += 1
    print("Статистика\n-Всего вопросов: ", window.total, "\n-Правильных ответов:", window.score)
    cur_question = randint(0, len(questions_list) - 1)
    q = questions_list[cur_question]
    ask(q)

def click_ok():
    if answer.text() == "Ответить":
        check_answer()
    else:
        next_question()

window.total = 0
window.score = 0
answer.clicked.connect(click_ok)
next_question()

window.resize(400, 300)

window.show()
app.exec_()
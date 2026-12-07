#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QButtonGroup, QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, QRadioButton, QPushButton, QLabel)


app = QApplication([])


window = QWidget()
window.setWindowTitle('Memory Card')

                #1часть работы | 1 дня
'''Интерфейс приложения Memory Card'''
btn_OK = QPushButton('Ответить') # кнопка ответа
lb_Question = QLabel('Какой национальности не существует?') # текст вопроса


RadioGroupBox = QGroupBox("Варианты ответов") # группа на экране для переключателей с ответами
answ_1 = QRadioButton('Энцы')
answ_2 = QRadioButton('Чулымцы')
answ_3 = QRadioButton('Смурфы')
answ_4 = QRadioButton('Алеуты')
RadioGroup = QButtonGroup() 
RadioGroup.addButton(answ_1)
RadioGroup.addButton(answ_2)
RadioGroup.addButton(answ_3)
RadioGroup.addButton(answ_4) 

layout_ans1 = QHBoxLayout()   
layout_ans2 = QVBoxLayout() # вертикальные будут внутри горизонтального
layout_ans3 = QVBoxLayout()
layout_ans2.addWidget(answ_1) # два ответа в первый столбец
layout_ans2.addWidget(answ_2)
layout_ans3.addWidget(answ_3) # два ответа во второй столбец
layout_ans3.addWidget(answ_4)


layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3) # разместили столбцы в одной строке


RadioGroupBox.setLayout(layout_ans1) # готова "панель" с вариантами ответов 

#----------------------------------------------------------
                #2часть работы | дня 1

#панель результата
AnsGroupBox = QGroupBox("Результат теста")
Resultinfo = QLabel('Правильно')
ResultOfResult = QLabel('Смурфы')

layout_res = QVBoxLayout()
layout_res.addWidget(Resultinfo, alignment=(Qt.AlignLeft | Qt.AlignTop))
layout_res.addWidget(ResultOfResult, alignment=Qt.AlignHCenter, stretch=2)
AnsGroupBox.setLayout(layout_res)
#----------------------------------------------------------
                # продолжение 1+2 часть работы | 1 дня
# Размещаем все виджеты в окне:
layout_line1 = QHBoxLayout() # вопрос
layout_line2 = QHBoxLayout() # варианты ответов или результат теста
layout_line3 = QHBoxLayout() # кнопка "Ответить"
layout_line1.addWidget(lb_Question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
layout_line2.addWidget(RadioGroupBox)

# Размещаем в одной строке обе панели, одна из них будет скрываться, другая показываться:
layout_line2.addWidget(RadioGroupBox)   
layout_line2.addWidget(AnsGroupBox)  
AnsGroupBox.hide() 

layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch=2) # кнопка должна быть большой
layout_line3.addStretch(1)


# Теперь созданные строки разместим друг под другой:
layout_card = QVBoxLayout()

layout_card.addLayout(layout_line1, stretch=2)
layout_card.addLayout(layout_line2, stretch=8)
layout_card.addStretch(1)
layout_card.addLayout(layout_line3, stretch=1)
layout_card.addStretch(1)
layout_card.setSpacing(5) # пробелы между содержимым

                # part 1 of work | day 2

# ----------------------------------------------------------
# Виджеты и макеты созданы, далее - функции:
# ----------------------------------------------------------
def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText('Следующий вопрос')

def show_question():
    AnsGroupBox.hide()
    RadioGroupBox.show()
    btn_OK.setText('Ответить')
    RadioGroup.setExclusive(False)
    answ_1.setChecked(False)
    answ_2.setChecked(False)
    answ_3.setChecked(False)
    answ_4.setChecked(False)
    RadioGroup.setExclusive(True)

def start_test():
    if btn_OK.text() == 'Ответить':
        show_result()
    elif btn_OK.text() == 'Следующий вопрос':
        show_question()

                #part 2 of work | day 2
    

btn_OK.clicked.connect(start_test)

window.setLayout(layout_card)
window.show()
app.exec()
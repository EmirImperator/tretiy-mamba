from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QListWidget
import random

app = QApplication([])
window = QWidget()

label_number = QLabel('?')
button_winner = QPushButton('Сгенерировать')
history = QListWidget() 
used = [] 

layout = QVBoxLayout()
# Добавляем виджеты строго по одному
layout.addWidget(label_number)
layout.addWidget(button_winner)
layout.addWidget(history)

def generate_winner():
   
    pool = [i for i in range(1, 101) if i not in used]
    if pool:
        num = random.choice(pool)
        used.append(num)
        label_number.setText(str(num))
        history.addItem(str(num))
        history.scrollToBottom() 
    else:
        label_number.setText("Числа кончились пошел отсюда гламурный") 

button_winner.clicked.connect(generate_winner)
window.setLayout(layout)
window.show()
app.exec()
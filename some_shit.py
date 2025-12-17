import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLineEdit, QPushButton,
                               QListWidget, QMessageBox)

class TodoApp(QWidget):
    def __init__(self, parent = ..., flags = ...):
        super().__init__()


        #хуячим окно
        self.setWindowTitle("Todo List App")
        self.resize(400, 300)


        #хуячим интерфейс
        self.layout = QVBoxLayout() #хуячим главный вертикальный лэйаут

        self.task_input = QLineEdit() #хуячим поле ввода задачи
        self.task_input.setPlaceholderText('Введите задачу здесь...')# хуячим плейсхолдер   

        self.task_input = QLineEdit() #хуячим поле ввода
        self.task_input.setPlaceholderText('Введите задачу здесь...')

        self.add_button = QPushButton('Добавить задачу') #хуячим кнопку добавления задачи
        self.delete_button = QPushButton('Удалить выбранную задачу') #хуячим кнопку удаления задачи
        self.clear_button = QPushButton('Очистить все задачи') #хуячим кнопку очистки всех задач

        self.tasks_list = QListWidget() #хуячим список задач

        #хуячим кнопки в горизонтальный лэйаут
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)

        #хуячим все в главный лэйаут
        self.layout.addWidget(self.task_input)
        self.layout.addWidget(self.add_button)
        self.layout.addWidget(self.tasks_list)
        self.layout.addLayout(button_layout)

        self.setLayout(self.layout)

        #хуячим функции к кнопкам
        self.add_button.clicked.connect(self.add_task)
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button.clicked.connect(self.clear_tasks)

        self.task_input.returnPressed.connect(self.add_task)  #хуячим добавление задачи по нажатию Enter

    def add_task(self):
        task = self.task_input.text().strip()
        if task:# хуячим проверку на пустую строку
            self.tasks_list.addItem(task)
            self.task_input.clear()
        else:
            QMessageBox.warning(self, 'Ошибка', 'Нельзя добавить пустую задачу!')

    def delete_task(self):
        selected_items = self.tasks_list.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, 'Ошибка', 'Нельзя удалить невыбранную задачу!')
            return
        for item in selected_items:
            self.tasks_list.takeItem(self.tasks_list.row(item))
    def clear_tasks(self):
        self.tasks_list.clear()            

if __name__ == '__main__':
    app = QApplication(sys.argv)
    todo_app = TodoApp()
    todo_app.show()
    sys.exit(app.exec_())


    
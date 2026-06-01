from pathlib import Path
from datetime import datetime

data_dir = Path(__file__).parent
data_file = data_dir / "data.txt"

def correct_choice():
    while True:
        try:
            choice = int(input('Выш выбор (1-4): '))
            return choice
        except: print('Введите число от 1 до 4')

def correct_date():
    while True:
        date = input('Введите дату (ГГГГ-ММ-ДД): ')
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError: print('Ошибка! Запишите дату в указанном формате')

def correct_rate():
    while True:
        try:
            rate = int(input('Введите оценку (1-10): '))
            if rate<1 or rate>10: print('Оценка должна быть целым числом от 1 до 10')
            else: return rate
        except: print('Оценка должна быть целым числом от 1 до 10')

def add():
    print('Добавление новой записи')
    date = correct_date()
    text = input('Введите текст наблюдения: ')
    rate = correct_rate()
    with open(data_file, 'a', encoding='utf-8') as file:
        print(f'{date} | {rate} | {text}', file=file)
        print('\nЗапись успешно добавлена!')

def listing():
    sr, kol = 0, 0
    print('Все записи\n    Дата   | Оценка |    Текст')
    with open(data_file, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        for line in lines: 
            print(line.strip())
            sr+=int(line.split(' | ')[1])
            kol+=1
    if kol>0: print(f'  Статистика:\nКоличество записей: {kol}\nСредняя оценка: {sr/kol}')
    else: print(f'  Статистика:\nКоличество записей: {kol}')

def clear():
    with open(data_file, 'w') as file: pass

while True:
    print('Выберите действие: \n1. Добавить запись\n2. Показать все записи\n3. Очистить журнал\n4. Выход')
    choice = correct_choice()
    if choice == 1: add()
    elif choice == 2: listing()
    elif choice == 3: clear()
    elif choice == 4: break
    else: print('Введите число от 1 до 4')

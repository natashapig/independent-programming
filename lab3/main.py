import datetime
import json
from pathlib import Path

data_dir = Path(__file__).parent
data_file = data_dir / "data.json"

def load():
    if not data_file.exists():
        return []
    if data_file.stat().st_size == 0:
        print("Внимание: файл заметок пуст. Будет создан новый список.")
        return []
    try:
        with open(data_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data
    except: print('Ошибка при загрузке файла')

def correct_choice():
    while True:
        try:
            choice = int(input('Выш выбор (1-4): '))
            return choice
        except: print('Введите число от 1 до 4')

def create():
    heading = input('Введите название заметки: ')
    text = input('Введите текст заметки: ')
    current_time = datetime.datetime.now().strftime("%d.%m.%Y %H:%M")
    data = {'heading': heading, 'text': text, 'datetime': current_time, "date": datetime.datetime.now().strftime("%d.%m.%Y")}
    notes = load()
    notes.append(data)
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)
        print('\nЗаметка успешно создана!')

def listing():
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            loaded_data = json.load(f)
            for string in loaded_data:
                print(f"{string['heading']} {string['datetime']}\n{string['text']}\n")
    except: print('Нет записей')

def search():
    kol = 0
    while True:
        time_search = input('Введите дату для поиска заметок в формате ДД.ММ.ГГГГ: ')
        try:
            times = time_search.split('.')
            day = int(times[0])
            month = int(times[1])
            year = int(times[2])
            d = datetime.date(year, month, day).strftime("%d.%m.%Y")
            break
        except:
            print('Неправильный формат ввода!')
            continue
    with open("data.json", "r", encoding="utf-8") as f:
        loaded_data = json.load(f)
        for string in loaded_data:
            if string['date'] == d:
                kol+=1
                print(f"{string['heading']} {string['datetime']}\n{string['text']}\n")
        print(f'Количество записей: {kol}')

while True:
    print('Дневник заметок \n\n1. Создать новую заметку \n2. Показать все заметки\n3. Найти заметку по дате\n4. Выход')
    choice = correct_choice()
    if choice == 1: create()
    elif choice == 2: listing()
    elif choice == 3: search()
    elif choice == 4: break
    else: print('Введите число от 1 до 4')

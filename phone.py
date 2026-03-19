import json
from pathlib import Path

def save_phonebook(phonebook, filename='phonebook.json'):
    """Сохраняет телефонную книгу в JSON-файл."""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(phonebook, f, ensure_ascii=False, indent=4)

def load_phonebook(filename='phonebook.json'):
    """Загружает телефонную книгу из JSON-файла. Если файла нет, возвращает пустой словарь."""
    if Path(filename).exists():
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        return {}
    
def add_phonebook(phonebook, name, phone):
    """Добавляет контакт в телефонную книгу."""
    phonebook[name] = phone

def remove_phonebook(phonebook, name):
    """Удаляет контакт в телефонной книге."""
    if name in phonebook:
        del phonebook[name]
        print(f'Контакт {name} удалён.')
    else:
        print(f'Контакт с именем "{name}" не найден.')

def show_phonebook(phonebook):
    """Показывает контакт в телефонной книге."""
    if not phonebook:
        print('Записная книжка пуста.')
        print()
    else:
        print("\nСписок контактов:")

        for name in sorted(phonebook):
            print(f'{name}: {phonebook[name]}')
        print()


def main():
    print('Телефонная книжка')
    print('----------------')

    phonebook = load_phonebook()

    while True:
        print('1. Добавить номер в телефонную книжку.')
        print('2. Удалить номер в телефонной книжке.')
        print('3. Показать все номера в телефонной книжке.')
        print('4. Показать количество контактов')
        print('5. Выход')

        print()
        choise = input('Введите номер меню для выбора: ')

        if choise == '1':
            book_name = input('Имя: ').strip()
            book_phone = input('Номер: ').strip()

            if len(book_name) == 0:
                print('Поле "Имя" - не может быть пустым!')
            elif len(book_phone) == 0: 
                print('Поле "Номер" не может быть пустым!')
            else:
                if book_name in phonebook:
                    confirm = input(f'Контакт {book_name} уже существует. Перезаписать? (да/нет): ').strip().lower()
                    if confirm not in ('да', 'lf', 'yes', 'y'):
                        print('Добавление отменено.')
                        continue

                add_phonebook(phonebook, book_name, book_phone)
                print(f'Контакт {book_name} добавлен.')
                
                save_phonebook(phonebook)

        elif choise == '2':
            name = input('Введите имя контакта для удаления: ').strip()

            if name:
                remove_phonebook(phonebook, name)
                save_phonebook(phonebook)
            else:
                print('Имя не может быть пустым.')
        elif choise == '3':
            show_phonebook(phonebook)
        elif choise == '4':
            print(f'\nВсего контактов: {len(phonebook)}\n')
        elif choise == '5':
            print('До свиданья!')
            break


if __name__ == '__main__':
    main()
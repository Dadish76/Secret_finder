import os

words = ['password', 'secret', 'token']

files = os.listdir('.')

for name in files:
    if os.path.isfile(name):
        with open(name, 'r', encoding='utf-8') as f:
            for line in f:
                for word in words:
                    if word in line.lower():
                        print(f"Найдено в {name}: {line.strip()}")
                        break
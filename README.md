# Config Parser (Variant 30)

Утилита командной строки для трансляции учебного конфигурационного языка в JSON.

## Описание
Парсер реализован с использованием библиотеки `lark`. Поддерживает числа в шестнадцатеричном формате, строки, массивы, а также объявление и вычисление констант.

## Сборка и запуск
Установка зависимостей:
`pip install -r requirements.txt`

Запуск транслятора в Windows:
`run.bat example1.conf output.json`

Запуск тестов в Windows:
`python -m unittest discover -s tests`

## Примеры
Смотрите файлы `example1.conf` и `example2.conf`.

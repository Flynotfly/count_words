# Count words

FastAPI-сервис для частотного анализа текстовых файлов с лемматизацией.
Принимает текстовый файл, приводит словоформы к базовой форме и возвращает частотную статистику в формате XLSX.

## Быстрый старт
 
### Требования
 
- Python 3.14
- uv

### Установка
 
```bash
git clone https://github.com/Flynotfly/count_words
cd count_words
uv sync
```

### Запуск
 
```bash
uv run uvicorn src.main:app --host 127.0.0.1 --port 8000
```

## Использование

### Postman
 
1. Метод: **POST**
2. URL: `http://127.0.0.1:8000/public/report/export`
3. Body - **form-data**
4. Key: `file` (тип **File**) - выберите текстовый файл
5. Send - Save Response - Save to a file

### Health-check
 
```
GET http://127.0.0.1:8000/public/health
```

## Генерация тестовых файлов
 
```bash
uv run python scripts/generate_test_file.py                           # 10 МБ
uv run python scripts/generate_test_file.py --size 100                # 100 МБ
uv run python scripts/generate_test_file.py --size 1000               # ~1 ГБ
uv run python scripts/generate_test_file.py --size 50 --name my.txt   # своё имя
```

Файлы сохраняются в папку `test_data/`.
 
## Формат результата (XLSX)
 
| Словоформа | Всего | В каждой строке |
|------------|-------|-----------------|
| житель     | 5     | 0,2,0,3,0       |
| город      | 3     | 1,0,1,0,1       |

# Lab Report Generator

Генератор звітів з лабораторних робіт у форматі .docx з точним дотриманням форматування шаблону університету.

## Технології

**Backend:**
- FastAPI
- python-docx
- Pydantic

**Frontend:**
- React 18
- Vite
- Axios

## Встановлення та запуск

### Backend

```bash
cd backend

# Створити віртуальне середовище (опціонально)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# або
venv\Scripts\activate  # Windows

# Встановити залежності
pip install -r requirements.txt

# Запустити сервер
python main.py
```

Backend буде доступний на `http://localhost:8000`

### Frontend

```bash
cd frontend

# Встановити залежності
npm install

# Запустити dev сервер
npm run dev
```

Frontend буде доступний на `http://localhost:5173`

## Використання

1. Запустіть backend та frontend
2. Відкрийте браузер на `http://localhost:5173`
3. Заповніть форму:
   - Титульна сторінка (номер ЛР, дисципліна, ПІБ, група, викладач)
   - Вступ (варіант, мета роботи)
   - Основна частина (додайте частини з описом, вкажіть кількість блоків коду та зображень)
   - Контрольні запитання (додайте питання та відповіді)
4. Натисніть "Згенерувати звіт"
5. Файл .docx автоматично завантажиться

## Формат згенерованого документа

Документ містить:
- Титульну сторінку з інформацією про університет, студента та викладача
- Варіант та мету роботи
- Основні частини з плейсхолдерами `[ВСТАВЬТЕ КОД ТУТ]` та `[ВСТАВЬТЕ ИЗОБРАЖЕНИЕ ТУТ]`
- Контрольні запитання з відповідями

Форматування:
- Шрифт: Times New Roman, 14pt
- Міжрядковий інтервал: 1.0
- Поля: ліве 56.7pt, праве 28.35pt, верхнє/нижнє 28.35pt
- Вирівнювання: по центру для заголовків, по ширині для тексту

## API Endpoints

- `GET /api/health` - Перевірка стану сервера
- `POST /api/generate` - Генерація звіту (приймає JSON з даними форми)

## Структура проекту

```
lab-report-generator/
├── backend/
│   ├── main.py              # FastAPI додаток
│   ├── generator.py         # Логіка генерації документа
│   ├── models.py            # Pydantic моделі
│   ├── formatting.py        # Константи форматування
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── components/
    │   ├── api/
    │   │   └── reportApi.js
    │   ├── App.jsx
    │   ├── App.css
    │   └── main.jsx
    ├── package.json
    ├── vite.config.js
    └── index.html
```

## Production Build

### Frontend

```bash
cd frontend
npm run build
npm run preview
```

Або можна налаштувати FastAPI для роздачі статичних файлів з `frontend/dist`.

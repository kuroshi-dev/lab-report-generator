import React, { useState } from 'react';
import { generateReport } from './api/reportApi';
import './App.css';

function App() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  // Title page data
  const [labNumber, setLabNumber] = useState(3);
  const [discipline, setDiscipline] = useState('Комп\'ютернi мережi');
  const [labTitle, setLabTitle] = useState('');
  const [studentName, setStudentName] = useState('');
  const [group, setGroup] = useState('');
  const [instructorName, setInstructorName] = useState('');
  const [instructorTitle, setInstructorTitle] = useState('');
  const [year, setYear] = useState(2025);

  // Introduction
  const [variant, setVariant] = useState('');
  const [goal, setGoal] = useState('');

  // Parts
  const [parts, setParts] = useState([
    { number: 1, title: '', description: '', code_sections: 1, image_sections: 1 }
  ]);

  // Questions
  const [questions, setQuestions] = useState([
    { number: 1, question: '', answer: '' }
  ]);

  const addPart = () => {
    setParts([...parts, {
      number: parts.length + 1,
      title: '',
      description: '',
      code_sections: 1,
      image_sections: 1
    }]);
  };

  const removePart = (index) => {
    const newParts = parts.filter((_, i) => i !== index);
    // Renumber parts
    newParts.forEach((part, i) => part.number = i + 1);
    setParts(newParts);
  };

  const updatePart = (index, field, value) => {
    const newParts = [...parts];
    newParts[index][field] = value;
    setParts(newParts);
  };

  const addQuestion = () => {
    setQuestions([...questions, {
      number: questions.length + 1,
      question: '',
      answer: ''
    }]);
  };

  const removeQuestion = (index) => {
    const newQuestions = questions.filter((_, i) => i !== index);
    // Renumber questions
    newQuestions.forEach((q, i) => q.number = i + 1);
    setQuestions(newQuestions);
  };

  const updateQuestion = (index, field, value) => {
    const newQuestions = [...questions];
    newQuestions[index][field] = value;
    setQuestions(newQuestions);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    const formData = {
      lab_number: labNumber,
      discipline,
      lab_title: labTitle,
      student_name: studentName,
      group,
      instructor_name: instructorName,
      instructor_title: instructorTitle,
      year,
      variant,
      goal,
      parts,
      questions
    };

    const result = await generateReport(formData);

    if (result.success) {
      alert('Звіт успішно згенеровано!');
    } else {
      setError(`Помилка: ${result.error}`);
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <h1>Генератор звітів з лабораторних робіт</h1>

      <form onSubmit={handleSubmit}>
        {/* Title Page Section */}
        <section className="form-section">
          <h2>Титульна сторінка</h2>

          <div className="form-row">
            <div className="form-group">
              <label>Номер ЛР:</label>
              <input
                type="number"
                value={labNumber}
                onChange={(e) => setLabNumber(parseInt(e.target.value))}
                required
              />
            </div>

            <div className="form-group">
              <label>Рік:</label>
              <input
                type="number"
                value={year}
                onChange={(e) => setYear(parseInt(e.target.value))}
                required
              />
            </div>
          </div>

          <div className="form-group">
            <label>Дисципліна:</label>
            <input
              type="text"
              value={discipline}
              onChange={(e) => setDiscipline(e.target.value)}
              required
            />
          </div>

          <div className="form-group">
            <label>Назва лабораторної роботи:</label>
            <input
              type="text"
              value={labTitle}
              onChange={(e) => setLabTitle(e.target.value)}
              required
            />
          </div>

          <div className="form-row">
            <div className="form-group">
              <label>ПІБ студента:</label>
              <input
                type="text"
                value={studentName}
                onChange={(e) => setStudentName(e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>Група:</label>
              <input
                type="text"
                value={group}
                onChange={(e) => setGroup(e.target.value)}
                required
              />
            </div>
          </div>

          <div className="form-group">
            <label>ПІБ викладача:</label>
            <input
              type="text"
              value={instructorName}
              onChange={(e) => setInstructorName(e.target.value)}
              required
            />
          </div>

          <div className="form-group">
            <label>Посада викладача:</label>
            <input
              type="text"
              value={instructorTitle}
              onChange={(e) => setInstructorTitle(e.target.value)}
              placeholder="асистент кафедри..."
              required
            />
          </div>
        </section>

        {/* Introduction Section */}
        <section className="form-section">
          <h2>Вступ</h2>

          <div className="form-group">
            <label>Варіант:</label>
            <input
              type="text"
              value={variant}
              onChange={(e) => setVariant(e.target.value)}
              placeholder="IV Варіант (1, 66, 24, 174)"
              required
            />
          </div>

          <div className="form-group">
            <label>Мета роботи:</label>
            <textarea
              value={goal}
              onChange={(e) => setGoal(e.target.value)}
              rows="3"
              required
            />
          </div>
        </section>

        {/* Parts Section */}
        <section className="form-section">
          <h2>Основна частина</h2>

          {parts.map((part, index) => (
            <div key={index} className="part-block">
              <div className="part-header">
                <h3>Частина {part.number}</h3>
                {parts.length > 1 && (
                  <button
                    type="button"
                    onClick={() => removePart(index)}
                    className="btn-remove"
                  >
                    Видалити
                  </button>
                )}
              </div>

              <div className="form-group">
                <label>Назва:</label>
                <input
                  type="text"
                  value={part.title}
                  onChange={(e) => updatePart(index, 'title', e.target.value)}
                  required
                />
              </div>

              <div className="form-group">
                <label>Опис:</label>
                <textarea
                  value={part.description}
                  onChange={(e) => updatePart(index, 'description', e.target.value)}
                  rows="3"
                />
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label>Кількість блоків коду:</label>
                  <input
                    type="number"
                    min="0"
                    value={part.code_sections}
                    onChange={(e) => updatePart(index, 'code_sections', parseInt(e.target.value))}
                  />
                </div>

                <div className="form-group">
                  <label>Кількість зображень:</label>
                  <input
                    type="number"
                    min="0"
                    value={part.image_sections}
                    onChange={(e) => updatePart(index, 'image_sections', parseInt(e.target.value))}
                  />
                </div>
              </div>
            </div>
          ))}

          <button type="button" onClick={addPart} className="btn-add">
            + Додати частину
          </button>
        </section>

        {/* Questions Section */}
        <section className="form-section">
          <h2>Контрольні запитання</h2>

          {questions.map((q, index) => (
            <div key={index} className="question-block">
              <div className="question-header">
                <h3>Питання {q.number}</h3>
                {questions.length > 1 && (
                  <button
                    type="button"
                    onClick={() => removeQuestion(index)}
                    className="btn-remove"
                  >
                    Видалити
                  </button>
                )}
              </div>

              <div className="form-group">
                <label>Питання:</label>
                <input
                  type="text"
                  value={q.question}
                  onChange={(e) => updateQuestion(index, 'question', e.target.value)}
                  required
                />
              </div>

              <div className="form-group">
                <label>Відповідь:</label>
                <textarea
                  value={q.answer}
                  onChange={(e) => updateQuestion(index, 'answer', e.target.value)}
                  rows="4"
                  required
                />
              </div>
            </div>
          ))}

          <button type="button" onClick={addQuestion} className="btn-add">
            + Додати питання
          </button>
        </section>

        {error && <div className="error-message">{error}</div>}

        <button type="submit" disabled={loading} className="btn-submit">
          {loading ? 'Генерація...' : 'Згенерувати звіт'}
        </button>
      </form>
    </div>
  );
}

export default App;

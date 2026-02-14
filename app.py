from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# Главная страница
@app.route('/')
def home():
    return "Welcome to the EGE platform!"

# Пример API для загрузки домашнего задания
@app.route('/upload_homework', methods=['POST'])
def upload_homework():
    # Загружаем файл из запроса
    file = request.files['file']
    file_path = os.path.join('uploads', file.filename)
    file.save(file_path)
    return jsonify({"message": "Homework uploaded successfully!"}), 200

# Запуск приложения
if __name__ == '__main__':
    app.run(debug=True)


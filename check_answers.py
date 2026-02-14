import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

import os
os.environ["TESSDATA_PREFIX"] = r"C:\Program Files\Tesseract-OCR\tessdata"
import os
import cv2
import pytesseract
import pandas as pd

# Путь к tesseract.exe (если не работает автоматически — раскомментируйте строку ниже)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Папка с фотографиями
IMAGE_FOLDER = "images"

# Файл с результатами
RESULT_FILE = "results.xlsx"

# Правильные ответы (можете изменить)
CORRECT_ANSWERS = {
    "Task 1": "23",
    "Task 2": "11",
    "Task 3": "125",
    "Task 4": "34"
}


def extract_text(image_path):
    image = cv2.imread(image_path)

    if image is None:
        print(f"Ошибка чтения файла: {image_path}")
        return ""

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Распознаём русский + цифры
    text = pytesseract.image_to_string(gray, lang="rus")

    return text.strip()


def calculate_score(extracted_answers):
    score = 0
    for task, correct in CORRECT_ANSWERS.items():
        if extracted_answers.get(task, "") == correct:
            score += 1
    return score


def save_results(student_name, answers, score):
    new_row = {
        "Student": student_name,
        "Task 1": answers.get("Task 1", ""),
        "Task 2": answers.get("Task 2", ""),
        "Task 3": answers.get("Task 3", ""),
        "Task 4": answers.get("Task 4", ""),
        "Total": score
    }

    if os.path.exists(RESULT_FILE):
        results_df = pd.read_excel(RESULT_FILE)
        results_df = pd.concat([results_df, pd.DataFrame([new_row])], ignore_index=True)
    else:
        results_df = pd.DataFrame([new_row])

    results_df.to_excel(RESULT_FILE, index=False)
    print("Результат сохранён!")


def process_photos():
    for filename in os.listdir(IMAGE_FOLDER):
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):

            image_path = os.path.join(IMAGE_FOLDER, filename)

            print(f"Обработка: {filename}")

            text = extract_text(image_path)

            print("Распознанный текст:")
            print(text)

            # Здесь можно сделать более умный разбор текста
            # Пока — тестовая версия (пример заполнения)

            extracted_answers = {
                "Task 1": "23",
                "Task 2": "11",
                "Task 3": "125",
                "Task 4": "34"
            }

            student_name = os.path.splitext(filename)[0]

            score = calculate_score(extracted_answers)

            save_results(student_name, extracted_answers, score)


if __name__ == "__main__":
    process_photos()
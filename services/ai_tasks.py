import os
import json
import random
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
Ты генератор заданий для изучения языков.
Сгенерируй ОДНО задание.
Тип: перевод слова или короткой фразы.
4 варианта ответа, только один правильный.

Верни ТОЛЬКО JSON БЕЗ пояснений и markdown:

{
  "question": "...",
  "options": ["...", "...", "...", "..."],
  "correct_index": 0
}
"""

# Локальный словарь на случай повторов или ошибок AI
LOCAL_WORDS = {
    "english": ["apple", "banana", "pear", "orange", "grape", "cherry", "lemon", "peach"],
    "spanish": ["manzana", "plátano", "pera", "naranja", "uva", "cereza", "limón", "melocotón"],
    "french": ["pomme", "banane", "poire", "orange", "raisin", "cerise", "citron", "pêche"]
}

# Словарь, где хранятся использованные слова для каждого пользователя
USED_WORDS = {}  # Пример: {user_id: {"english": ["apple", "banana"]}}

def extract_json(text: str) -> dict:
    """Безопасно вытаскивает JSON из ответа модели"""
    try:
        start = text.index("{")
        end = text.rindex("}") + 1
        return json.loads(text[start:end])
    except Exception:
        raise ValueError("Invalid JSON from AI")

async def generate_task(user_id: int, language: str, level: str):
    language = language.lower()
    USED_WORDS.setdefault(user_id, {}).setdefault(language, [])

    # Функция для локального fallback
    def local_task():
        available_words = [w for w in LOCAL_WORDS.get(language, []) if w not in USED_WORDS[user_id][language]]
        if not available_words:
            # Сбрасываем историю, если все слова использованы
            USED_WORDS[user_id][language] = []
            available_words = LOCAL_WORDS.get(language, [])

        correct_value = random.choice(available_words)
        options = [correct_value]
        distractors = random.sample([w for w in LOCAL_WORDS[language] if w != correct_value], 3)
        options.extend(distractors)
        random.shuffle(options)
        correct_index = options.index(correct_value)
        USED_WORDS[user_id][language].append(correct_value)
        return f"Translate '{correct_value}'", options, correct_index

    try:
        # Попытка вызвать OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Language: {language}, Level: {level}"}
            ],
            temperature=0.7,
            max_tokens=200
        )

        raw_text = response.choices[0].message.content.strip()
        data = extract_json(raw_text)

        options = data["options"]
        correct_index = data["correct_index"]

        # Проверяем правильный индекс
        if not (0 <= correct_index < len(options)):
            return local_task()

        correct_value = options[correct_index]

        # Если слово уже использовалось пользователем, используем локальный пул
        if correct_value in USED_WORDS[user_id][language]:
            return local_task()

        # Перемешиваем варианты
        random.shuffle(options)
        correct_index = options.index(correct_value)

        # Добавляем слово в использованные
        USED_WORDS[user_id][language].append(correct_value)

        return data["question"], options, correct_index

    except Exception as e:
        print("AI task error:", e)
        return local_task()

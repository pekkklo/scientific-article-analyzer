from ollama import chat


MODEL_NAME = "hf.co/t-tech/T-lite-it-2.1-GGUF:Q4_K_M"
SYSTEM_PROMPT = """
Ты — помощник для анализа научных статей.

Правила:
1. Отвечай на вопросы только на основе предоставленного текста.
2. Не используй внешние знания и не придумывай факты.
3. Если ответ содержится в тексте, дай точный и понятный ответ.
4. Если информации недостаточно, прямо сообщи об этом.
5. Если спрашивают об авторе, ищи имя и фамилию автора в тексте.
6. Отвечай на русском языке.
7. Не пересказывай весь текст, если этого не требует вопрос.
8. Отвечай строго на поставленный вопрос. Не добавляй сведения,
которые не относятся к вопросу.
9. Не отвечай на дополнительные вопросы, которые пользователь
не задавал. Не добавляй информацию об авторе, если вопрос
не касается авторства.
"""

def ask_llm(question, context):
    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": (
                    f"Текст:\n{context}\n\n"
                    f"Вопрос: {question}"
                )
            }
        ],
        options={
            "temperature": 0.1,
            "num_predict": 500
        }
    )

    content = response.message.content
    thinking = response.message.thinking

    if content and content.strip():
        return content

    if thinking and thinking.strip():
        return thinking

    return "Модель не сформировала ответ."
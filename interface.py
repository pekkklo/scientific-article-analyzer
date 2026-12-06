import gradio as gr
from chunking import split_into_chunks
from search_chunks import semantic_search
from llm import ask_llm
from embeddings import embed_chunks

def create_interface(chunk_size, overlap):

    def process_files(files, questions):
        if not files:
            return "Загрузите хотя бы один PDF."

        if not questions.strip():
            return "Введите хотя бы один исследовательский вопрос."

        question_list = [
            question.strip()
            for question in questions.splitlines()
            if question.strip()
        ]

        result = ""

        for file in files:
            chunks = split_into_chunks(
                file.name,
                chunk_size=chunk_size,
                overlap=overlap
            )
            
            chunks = embed_chunks(chunks)
            
            result += f"\nДОКУМЕНТ: {file.name}\n"
            result += "=" * 60 + "\n"

            for question in question_list:
                found_chunks = semantic_search(
                    chunks,
                    question,
                    top_k=3,
                    min_similarity=0.5
                )

                if not found_chunks:
                    result += f"\nВопрос: {question}\n"
                    result += "Подходящие фрагменты не найдены.\n"
                    continue

                context = "\n\n".join(
                    f"[Страница {chunk['page']}]\n{chunk['text']}"
                    for chunk in found_chunks
                )

                answer = ask_llm(question, context)
                
                result += f"\nВопрос: {question}\n"
                result += f"Ответ: {answer}\n"

                pages = sorted(set(
                    chunk["page"] for chunk in found_chunks
                ))

                result += "Источники: "
                result += ", ".join(map(str, pages)) + "\n"

        return result

    with gr.Blocks() as demo:
        gr.Markdown("# Система анализа научных статей")
        gr.Markdown("Загрузите статьи и укажите исследовательские вопросы.")

        files_input = gr.File(
            label="Научные статьи (PDF)",
            file_count="multiple",
            file_types=[".pdf"]
        )

        questions_input = gr.Textbox(
            label="Исследовательские вопросы",
            placeholder="Введите каждый вопрос с новой строки",
            lines=5
        )

        submit_button = gr.Button("Начать анализ")

        output = gr.Textbox(
            label="Результат",
            lines=15
        )

        submit_button.click(
            fn=process_files,
            inputs=[files_input, questions_input],
            outputs=output
        )

    return demo

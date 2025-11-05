from django.shortcuts import render, redirect
from django.views import View
from google import genai
from decouple import config
from .models import Chat
from pydantic import BaseModel
import json

# Initialize Gemini client
client = genai.Client(api_key=config('GEMINI_API_KEY'))

# Define expected JSON structure
class QA(BaseModel):
    question: str
    answer: str


class AIHome(View):
    def get(self, request, *args, **kwargs):
        history = Chat.objects.all().order_by('-created_at')
        selected_chat = None

        chat_id = request.GET.get("chat_id")
        if chat_id:
            selected_chat = Chat.objects.filter(id=chat_id).first()

        if not selected_chat and history.exists():
            selected_chat = history.first()

        return render(request, 'question_ai/page.html', {
            'history': history,
            'selected_chat': selected_chat
        })

    def post(self, request, *args, **kwargs):
        user_question = request.POST.get("question", "").strip()

        # ✅ Block empty submissions
        if not user_question:
            history = Chat.objects.all().order_by('-created_at')
            return render(request, 'question_ai/page.html', {
                'history': history,
                'selected_chat': None,
                'error': "Please enter a topic or question before submitting."
            })

        prompt = f"""
        You are an expert technical interviewer.

        Based on the user's input, generate 20 interview questions and answers.
        If the user enters a programming language or framework name
        (e.g. Python, Django, JavaScript, SQL, etc.), generate 20 questions and short answers for that topic.

        Include a mix of beginner, intermediate, and advanced levels.
        Keep answers short (2–4 sentences) and add small code snippets if relevant.

        Format the result as a JSON array with this structure:
        [
            {{
                "question": "What is Python?",
                "answer": "Python is an interpreted, high-level programming language..."
            }},
            ...
        ]

        User input: {user_question}
        """

        # 🔹 Call Gemini
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_schema": list[QA],
            },
        )

        ai_answer = []
        try:
            if response.candidates and response.candidates[0].content.parts:
                raw_text = response.candidates[0].content.parts[0].text.strip()
                ai_answer = json.loads(raw_text)
        except Exception as e:
            print("❌ Error parsing AI response:", e)
            ai_answer = [{"question": "Error", "answer": "AI failed to produce a valid JSON response."}]

        # Save chat
        chat = Chat.objects.create(question=user_question, answer=ai_answer)
        history = Chat.objects.all().order_by('-created_at')

        return render(request, 'question_ai/page.html', {
            'history': history,
            'selected_chat': chat
        })


class AiDeleteView(View):
    def get(self, request, *args, **kwargs):
        uuid = kwargs.get('uuid')
        chat = Chat.objects.get(uuid=uuid)
        chat.delete()
        return redirect('home')

import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt


def home(request):
    return render(request, "home.html")


def hello(request):
    context = {
        "name": "Michelle",
        "role": "Graduate AI Engineer",
        "project_name": "Enterprise AI Event Management Platform",
    }
    return render(request, "hello.html", context)


def chat(request):
    return render(request, "chat.html")


def api_health(request):
    return JsonResponse({
        "status": "ok",
        "service": "Enterprise AI Event Management Platform",
        "message": "Django backend API is running successfully."
    })


def api_events(request):
    if request.method == "GET":
        events = [
            {
                "id": 1,
                "title": "AI Strategy Workshop",
                "location": "London",
                "status": "planned"
            },
            {
                "id": 2,
                "title": "Enterprise Product Demo",
                "location": "Manchester",
                "status": "confirmed"
            },
            {
                "id": 3,
                "title": "Internal RAG Training Session",
                "location": "Online",
                "status": "draft"
            }
        ]

        return JsonResponse({
            "count": len(events),
            "events": events
        })

    return JsonResponse({
        "error": "Method not allowed. Please use GET."
    }, status=405)


@csrf_exempt
def api_chat_preview(request):
    if request.method == "GET":
        return JsonResponse({
            "message": "This is the AI chat preview API.",
            "instruction": "Send a POST request with JSON data, for example: {'question': 'How can AI help with event planning?'}"
        })

    if request.method == "POST":
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({
                "error": "Invalid JSON format."
            }, status=400)

        question = data.get("question")

        if not question:
            return JsonResponse({
                "error": "Missing required field: question"
            }, status=400)

        return JsonResponse({
            "question": question,
            "answer": "This is a simulated AI response. Later, this endpoint will call the OpenAI API and use RAG to answer based on enterprise event documents.",
            "status": "success"
        })

    return JsonResponse({
        "error": "Method not allowed. Please use GET or POST."
    }, status=405)
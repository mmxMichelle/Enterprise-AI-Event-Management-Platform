from django.shortcuts import render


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
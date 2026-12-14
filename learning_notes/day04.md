# Day 04 - REST Basics, GET, POST, and JSON

**Date:** 2026-07-17

---

# Today's Objective

Learn the basics of REST-style API development in Django.

In previous lessons, Django returned either plain text or HTML pages.

Today, Django returned structured JSON responses through API endpoints. This is an important step because modern AI applications usually require communication between the frontend, backend, database, and AI services through APIs.

---

# What I Learned

## 1. HTML Pages vs JSON APIs

In Day 03, Django returned HTML pages using `render()`.

Example:

```python
return render(request, "home.html")
```

This type of response is designed for human users to view in a browser.

In Day 04, Django returned JSON data using `JsonResponse`.

Example:

```python
return JsonResponse({
    "status": "ok",
    "message": "Django backend API is running successfully."
})
```

This type of response is designed for software systems to read.

The key distinction is:

```text
HTML = for human users
JSON = for software systems
```

For example, a browser user sees an HTML page, but frontend JavaScript, mobile apps, or other backend services usually communicate with a server using JSON APIs.

---

## 2. API

An API, or Application Programming Interface, is a structured way for software systems to communicate with each other.

In a Django web application, an API endpoint receives an HTTP request and returns a structured response, often in JSON format.

Today I created the following API endpoints:

```text
/api/health/
/api/events/
/api/chat-preview/
```

These endpoints represent the beginning of the backend API layer of the Enterprise AI Event Management Platform.

---

## 3. Endpoint

An endpoint is a specific URL where an API can be accessed.

For example:

```text
/api/events/
```

is an endpoint that returns event data.

```text
/api/chat-preview/
```

is an endpoint that simulates an AI chatbot response.

An endpoint is usually defined by two things:

```text
1. URL path
2. HTTP method
```

For example:

```text
GET /api/events/
```

means the client wants to retrieve event data.

```text
POST /api/chat-preview/
```

means the client wants to submit a chatbot question.

---

## 4. `JsonResponse`

`JsonResponse` is a Django class used to return JSON data from a View.

Example:

```python
return JsonResponse({
    "status": "ok",
    "service": "Enterprise AI Event Management Platform",
    "message": "Django backend API is running successfully."
})
```

It converts a Python dictionary into a JSON-formatted HTTP response.

In Python, the data is represented as a dictionary:

```python
{
    "status": "ok",
    "message": "Django backend API is running successfully."
}
```

In the HTTP response, the client receives JSON:

```json
{
  "status": "ok",
  "message": "Django backend API is running successfully."
}
```

This is essential for API development because clients usually expect structured data rather than full HTML pages.

---

## 5. GET Requests

A GET request is used to retrieve data from the server.

Today, I used GET requests for:

```text
/api/health/
/api/events/
/api/chat-preview/
```

For example, when visiting:

```text
http://127.0.0.1:8000/api/events/
```

Django returned a JSON response containing simulated event records.

In the code, I checked whether the request method was GET:

```python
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
```

The purpose of GET is to read or retrieve information. It should generally not change server-side data.

---

## 6. POST Requests

A POST request is used to submit data to the server.

Today, I tested a POST request using `curl`:

```bash
curl -X POST http://127.0.0.1:8000/api/chat-preview/ \
  -H "Content-Type: application/json" \
  -d '{"question": "How can AI help with enterprise event planning?"}'
```

This command sends JSON data to the Django backend.

The submitted JSON body was:

```json
{
  "question": "How can AI help with enterprise event planning?"
}
```

The API then returned a simulated AI response:

```json
{
  "question": "How can AI help with enterprise event planning?",
  "answer": "This is a simulated AI response. Later, this endpoint will call the OpenAI API and use RAG to answer based on enterprise event documents.",
  "status": "success"
}
```

This represents the future structure of the real AI chatbot API.

---

## 7. `request.method`

`request.method` tells Django which HTTP method was used for the incoming request.

Example:

```python
if request.method == "GET":
```

and:

```python
if request.method == "POST":
```

This allows the same View function to behave differently depending on the type of request.

In the `/api/chat-preview/` endpoint:

- `GET` returns instructions about how to use the API.
- `POST` receives a chatbot question and returns a simulated AI answer.

This design is useful because the same endpoint can support different actions depending on the request method.

---

## 8. `request.body` and `json.loads()`

When a client sends JSON data in a POST request, Django stores the raw request body in:

```python
request.body
```

However, `request.body` is raw data. To use it as a Python dictionary, it must be parsed.

Today, I used:

```python
data = json.loads(request.body)
```

This converts the JSON request body into a Python dictionary.

For example, this JSON:

```json
{
  "question": "How can AI help with enterprise event planning?"
}
```

becomes this Python dictionary:

```python
{
    "question": "How can AI help with enterprise event planning?"
}
```

Then I accessed the submitted question using:

```python
question = data.get("question")
```

This is important because future chatbot requests will also send user input in the request body.

---

## 9. Error Handling in APIs

Today I added structured error handling to the API.

### Invalid JSON

If the client sends invalid JSON, the API returns:

```python
return JsonResponse({
    "error": "Invalid JSON format."
}, status=400)
```

The status code `400` means:

```text
Bad Request
```

This indicates that the client sent a request that the server could not understand.

---

### Missing Required Field

If the client does not provide the required `question` field, the API returns:

```python
return JsonResponse({
    "error": "Missing required field: question"
}, status=400)
```

This makes the API more reliable because it clearly tells the client what is missing.

---

### Unsupported HTTP Method

If the client uses an unsupported HTTP method, the API returns:

```python
return JsonResponse({
    "error": "Method not allowed. Please use GET or POST."
}, status=405)
```

The status code `405` means:

```text
Method Not Allowed
```

This means the URL exists, but the request method is not supported for that endpoint.

---

## 10. `@csrf_exempt`

Today I used:

```python
@csrf_exempt
def api_chat_preview(request):
```

This temporarily disables Django's CSRF protection for the `api_chat_preview` endpoint.

This was necessary for local testing with `curl`, because `curl` does not automatically include a CSRF token.

However, this is only acceptable for learning and local testing.

In a production system, CSRF protection should not be disabled casually. Later, the project should use a more appropriate approach, such as:

- CSRF tokens for HTML forms
- proper API authentication
- Django REST Framework authentication
- token-based authentication

---

# Code Implemented

## `backend/views.py`

```python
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
```

---

## `config/urls.py`

```python
from django.contrib import admin
from django.urls import path
from backend import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.home, name="home"),
    path("hello/", views.hello, name="hello"),
    path("chat/", views.chat, name="chat"),

    path("api/health/", views.api_health, name="api_health"),
    path("api/events/", views.api_events, name="api_events"),
    path("api/chat-preview/", views.api_chat_preview, name="api_chat_preview"),
]
```

---

# Tasks Completed

- Added REST-style JSON API endpoints.
- Created `/api/health/`.
- Created `/api/events/`.
- Created `/api/chat-preview/`.
- Used `JsonResponse` to return JSON data.
- Used GET requests to retrieve data.
- Used POST requests to submit data.
- Parsed JSON request bodies using `json.loads(request.body)`.
- Used `request.method` to separate GET and POST logic.
- Added basic API error handling.
- Tested GET endpoints using the browser.
- Tested POST endpoint using `curl`.
- Successfully returned a simulated AI chatbot response.

---

# Testing

## 1. Run Django Server

```bash
python manage.py runserver
```

---

## 2. Test Health API

Open in browser:

```text
http://127.0.0.1:8000/api/health/
```

Expected response:

```json
{
  "status": "ok",
  "service": "Enterprise AI Event Management Platform",
  "message": "Django backend API is running successfully."
}
```

---

## 3. Test Events API

Open in browser:

```text
http://127.0.0.1:8000/api/events/
```

Expected response:

```json
{
  "count": 3,
  "events": [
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
}
```

---

## 4. Test Chat Preview API with GET

Open in browser:

```text
http://127.0.0.1:8000/api/chat-preview/
```

Expected response:

```json
{
  "message": "This is the AI chat preview API.",
  "instruction": "Send a POST request with JSON data, for example: {'question': 'How can AI help with event planning?'}"
}
```

---

## 5. Test Chat Preview API with POST

Run in Terminal:

```bash
curl -X POST http://127.0.0.1:8000/api/chat-preview/ \
  -H "Content-Type: application/json" \
  -d '{"question": "How can AI help with enterprise event planning?"}'
```

Expected response:

```json
{
  "question": "How can AI help with enterprise event planning?",
  "answer": "This is a simulated AI response. Later, this endpoint will call the OpenAI API and use RAG to answer based on enterprise event documents.",
  "status": "success"
}
```

---

# Architecture

Day04 introduced two types of Django responses.

## Route A: HTML Page Response

```text
Browser
↓
GET /
↓
config/urls.py
↓
views.home()
↓
render(request, "home.html")
↓
HTML Response
↓
Browser displays webpage
```

## Route B: JSON API Response

```text
Client / Browser / curl
↓
GET or POST /api/...
↓
config/urls.py
↓
API View Function
↓
request.method check
↓
Business Logic
↓
JsonResponse(...)
↓
JSON Response
↓
Client reads structured data
```

The project now has both user-facing pages and API endpoints:

```text
Enterprise AI Event Management Platform

User-facing Web Pages
├── /
├── /hello/
└── /chat/

API Endpoints
├── /api/health/
├── /api/events/
└── /api/chat-preview/
```

---

# Problems Encountered

The main conceptual challenge was understanding that not every Django response needs to be an HTML page.

A Django View can return different response types:

- plain text using `HttpResponse`
- HTML pages using `render()`
- JSON data using `JsonResponse`

Today I understood that APIs are essential because modern applications often require communication between different software components, not only between a browser and a webpage.

---

# Debugging Notes

## 1. API Returns 404

Possible cause:

The URL path may not be registered in `config/urls.py`.

Check that the following routes exist:

```python
path("api/health/", views.api_health, name="api_health")
path("api/events/", views.api_events, name="api_events")
path("api/chat-preview/", views.api_chat_preview, name="api_chat_preview")
```

Also check that the browser URL includes the final slash:

```text
http://127.0.0.1:8000/api/health/
```

---

## 2. `JsonResponse` Is Not Defined

Possible cause:

`JsonResponse` was not imported.

Correct import:

```python
from django.http import JsonResponse
```

---

## 3. `json` Is Not Defined

Possible cause:

The Python `json` module was not imported.

Correct import:

```python
import json
```

---

## 4. POST Request Fails

Possible causes:

- Django server is not running.
- The `curl` command has invalid syntax.
- The JSON body is not valid.
- The endpoint URL is incorrect.
- `@csrf_exempt` was not added for local curl testing.

Correct test command:

```bash
curl -X POST http://127.0.0.1:8000/api/chat-preview/ \
  -H "Content-Type: application/json" \
  -d '{"question": "How can AI help with enterprise event planning?"}'
```

---

# Interview Notes

## Question 1

What is an API?

Answer:

An API, or Application Programming Interface, is a structured way for software systems to communicate with each other. In a web application, an API endpoint receives HTTP requests and returns structured responses, often in JSON format.

---

## Question 2

What is JSON?

Answer:

JSON, or JavaScript Object Notation, is a lightweight data format commonly used for exchanging data between clients and servers. It is structured as key-value pairs and is easy for both humans and machines to read.

---

## Question 3

What is the difference between GET and POST?

Answer:

GET is used to retrieve data from the server, while POST is used to submit data to the server.

For example, retrieving a list of events should use GET, while submitting a chatbot question should use POST.

---

## Question 4

What does `JsonResponse` do in Django?

Answer:

`JsonResponse` converts a Python dictionary into a JSON-formatted HTTP response. It is commonly used when building API endpoints in Django.

---

## Question 5

What is `request.method`?

Answer:

`request.method` is a Django request attribute that tells the View which HTTP method was used, such as GET or POST. It allows the View to execute different logic depending on the request type.

---

## Question 6

What is `request.body`?

Answer:

`request.body` contains the raw body data sent by the client in an HTTP request. In this lesson, the POST request body contained JSON data submitted by the client.

---

## Question 7

Why do APIs need error handling?

Answer:

APIs need error handling so that clients can understand what went wrong. For example, if the client sends invalid JSON or forgets a required field, the server should return a clear error message and an appropriate HTTP status code.

---

## Question 8

What does HTTP status code 400 mean?

Answer:

Status code 400 means Bad Request. It indicates that the client sent a request that the server could not process, usually because the request format or required data was invalid.

---

## Question 9

What does HTTP status code 405 mean?

Answer:

Status code 405 means Method Not Allowed. It indicates that the requested URL exists, but the HTTP method used by the client is not supported for that endpoint.

---

## Question 10

Why was `@csrf_exempt` used in this lesson?

Answer:

`@csrf_exempt` was used to allow local POST testing with `curl`, because the request did not include a CSRF token. However, this should be treated as a temporary learning-stage solution rather than a production-level security practice.

---

# Reflection

Today I learned the foundation of backend API development.

This is a major step toward building a real AI engineering product because the AI chatbot will not work only by rendering static HTML pages.

The frontend will need to send user questions to the backend. The backend will process the question, call AI services, optionally use RAG to retrieve relevant enterprise knowledge, and return an AI-generated answer as structured JSON.

The `/api/chat-preview/` endpoint is currently simulated, but it represents the future structure of the real AI chatbot API.

---

# Next Step

Day 05 will connect the frontend chat page to the backend API.

The goal will be to make the `/chat/` page send a real request to:

```text
/api/chat-preview/
```

and display the JSON response on the page.

Day 05 will introduce:

```text
JavaScript fetch()
```

The target workflow will be:

```text
User types a question in chat.html
↓
JavaScript captures the input
↓
fetch() sends a POST request to Django API
↓
Django returns JSON response
↓
JavaScript displays the answer on the page
```

This will be the first real frontend-backend interaction in the project.
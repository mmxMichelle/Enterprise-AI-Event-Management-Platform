# Day 02 - URL Routing in Django

**Date:** 2026-07-01

---

# Today's Objective

Learn how Django routes incoming HTTP requests to different Python functions (Views).

Instead of always displaying the default Django page, create our own URLs and responses.

---

# What I Learned

## 1. URL Routing

Django does not directly execute Python functions when a request arrives.

Instead, every incoming request is first sent to `urls.py`, which acts as a routing table.

The routing table determines which View should handle the request.

Example:

Browser

↓

GET /hello/

↓

urls.py

↓

views.hello()

↓

HttpResponse

↓

Browser

---

## 2. View Function

A View is a Python function responsible for handling an HTTP request and returning an HTTP response.

Example:

```python
def hello(request):
    return HttpResponse("Hello Michelle!")
```

The browser never directly calls the View.

Instead, Django calls the View after matching the URL.

---

## 3. HttpResponse

`HttpResponse` is a Django object used to send data back to the browser.

Today we returned plain text.

In later lessons we will return:

- HTML
- JSON
- API responses

---

## 4. Why Do We Need urls.py?

Without URL routing, every request would have to be handled manually using many if/elif statements.

As applications grow larger, routing tables make the project much easier to organise and maintain.

This design follows the software engineering principle of **Separation of Concerns**, where request routing and business logic are kept independent.

---

# Tasks Completed

- Created `backend/views.py`
- Implemented three View functions:
  - home()
  - hello()
  - chat()
- Modified `config/urls.py`
- Successfully routed:
  - /
  - /hello/
  - /chat/
- Understood how Django dispatches requests using URL Routing.

---

# Architecture

Browser

↓

HTTP Request

↓

Django Development Server

↓

config/urls.py

↓

Matched View

↓

HttpResponse

↓

Browser

---

# Problems Encountered

Initially, I thought Django directly executed Python code when a browser visited a URL.

After today's lesson, I understood that Django first checks `urls.py`, finds the matching route, then calls the corresponding View.

---

# Interview Notes

## Question 1

What is URL Routing?

Answer:

URL Routing is the process of mapping incoming URLs to the appropriate View functions.

---

## Question 2

Why does Django use urls.py?

Answer:

It separates request dispatching from business logic, making applications easier to organise and maintain.

---

## Question 3

What is a View?

Answer:

A View is a Python function (or class) that receives an HTTP request and returns an HTTP response.

---

## Question 4

Why does every View receive a request parameter?

Answer:

Because Django automatically passes the HTTP Request object into the View.

The request object contains information such as:

- HTTP Method
- Headers
- Cookies
- User
- Request Body

Although we did not use it today, it will become essential in later lessons.

---

# Reflection

Today I built my first real Django functionality.

More importantly, I understood how Django determines which Python function should process each incoming request.

Rather than directly executing Python code, Django uses URL Routing to organise the application in a scalable way.

---

# Next Step

Day 03

Learn Django Templates.

Instead of returning plain text with HttpResponse, we will generate real HTML pages for the browser.
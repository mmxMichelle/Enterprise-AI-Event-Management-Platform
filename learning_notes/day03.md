# Day 03 - Django Templates and Real Web Pages

**Date:** 2026-07-01

---

# Today's Objective

Learn how Django renders real HTML pages using Templates.

In Day 02, each View returned plain text through `HttpResponse`.

In Day 03, the project moved from plain text responses to full HTML web pages using Django's `render()` function and the Template system.

---

# What I Learned

## 1. From HttpResponse to Templates

Previously, the View directly returned text:

```python
return HttpResponse("Hello Michelle!")
```

This works for basic testing, but it is not suitable for real web applications because HTML pages are usually large, structured, and reusable.

Today, the View returned an HTML page through `render()`:

```python
return render(request, "home.html")
```

This means the View no longer directly writes the full page content. Instead, it delegates page presentation to a Template file.

---

## 2. The Role of `render()`

`render()` connects three important parts:

* the incoming HTTP request
* the HTML Template
* optional data passed from Python to the page

Example:

```python
return render(request, "hello.html", context)
```

Internally, Django finds the Template, fills in any dynamic variables, generates final HTML, and returns it as an HTTP Response.

---

## 3. Template Directory Configuration

In `config/settings.py`, the Template directory was configured as:

```python
'DIRS': [BASE_DIR / "templates"]
```

This tells Django to search for HTML files inside the project-level `templates/` folder.

Without this configuration, Django may raise a `TemplateDoesNotExist` error because it does not know where to find the HTML files.

---

## 4. Template Variables

The View can pass Python data to an HTML Template through a context dictionary.

Example:

```python
context = {
    "name": "Michelle",
    "role": "Graduate AI Engineer",
    "project_name": "Enterprise AI Event Management Platform",
}
```

Inside the Template, these values can be displayed using:

```html
{{ name }}
{{ role }}
{{ project_name }}
```

This allows Django to generate dynamic pages instead of fixed static pages.

---

## 5. Template Inheritance

Today, I created a shared `base.html` file.

Other pages extend it using:

```html
{% extends "base.html" %}
```

The purpose of `base.html` is to store common page structure, such as:

* HTML boilerplate
* navigation bar
* global CSS
* footer
* layout structure

Individual pages only need to define their own content inside:

```html
{% block content %}
{% endblock %}
```

This avoids duplication and makes the project easier to maintain.

---

# Tasks Completed

* Created a project-level `templates/` folder.
* Modified `config/settings.py` to include the Template directory.
* Modified `backend/views.py` to use `render()` instead of `HttpResponse`.
* Created `templates/base.html`.
* Created `templates/home.html`.
* Created `templates/hello.html`.
* Created `templates/chat.html`.
* Successfully displayed three complete web pages:

  * `/`
  * `/hello/`
  * `/chat/`

---

# Architecture

```text
Browser
↓
HTTP Request
↓
Django Development Server
↓
config/urls.py
↓
Matched View in backend/views.py
↓
render()
↓
Django Template Engine
↓
HTML Template
↓
Final HTML Response
↓
Browser
```

---

# Problems Encountered

The main conceptual challenge today was understanding that the View does not have to directly return plain text.

Instead, the View can ask Django to render a separate HTML Template.

This separates backend request handling from frontend page presentation.

---

# Interview Notes

## Question 1

What is a Django Template?

Answer:

A Django Template is an HTML file that can contain dynamic variables and Template syntax. It allows Django to generate final HTML pages based on data passed from Views.

---

## Question 2

What does `render()` do in Django?

Answer:

`render()` combines an HTTP request, a Template file, and optional context data. It produces a final HTML response and sends it back to the browser.

---

## Question 3

Why should HTML not be written directly inside Views?

Answer:

Writing HTML directly inside Views mixes backend logic with frontend presentation. This makes the code difficult to maintain, reuse, and scale. Templates solve this by separating page structure from request-handling logic.

---

## Question 4

What is Template inheritance?

Answer:

Template inheritance allows one Template to reuse the structure of another Template. A common base Template can define shared layout, while child Templates fill in specific content blocks.

---

## Question 5

Why is `base.html` useful?

Answer:

`base.html` stores shared page elements such as the navigation bar, global styling, and footer. This prevents repeated code across multiple pages and improves maintainability.

---

# Reflection

Today I moved from returning plain text responses to building actual HTML web pages.

This is an important transition because real web applications need structured, reusable, and maintainable page rendering.

I also learned that Django separates responsibilities clearly:

* `urls.py` maps URLs to Views.
* `views.py` handles requests and decides what to return.
* Templates define how the final page looks.

This structure will later support the AI chatbot interface, event management pages, REST API integration, and RAG-powered knowledge-based responses.

---

# Next Step

Day 04 will introduce static files, including CSS.

The goal will be to move inline CSS out of `base.html` and into a separate static CSS file, which is closer to professional frontend project structure.

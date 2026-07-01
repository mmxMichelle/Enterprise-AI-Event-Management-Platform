# Day 01 - How the Web Works

**Date:** 2026-06-30

---

# Today's Objective

Understand the fundamental communication process between a web browser and a web server.

Instead of treating a website as a collection of files, learn that every web page is generated through communication using HTTP.

---

# What I Learned

## 1. The Web is a Conversation

A web application is fundamentally a conversation between a client and a server.

The communication process is:

Browser

↓

HTTP Request

↓

Django Server

↓

HTTP Response

↓

Browser

Every interaction follows this pattern.

---

## 2. Browser vs Server

The browser is the client.

Its responsibilities are:

- Send HTTP requests
- Receive HTTP responses
- Display web pages

The server waits for incoming requests and returns appropriate responses.

---

## 3. localhost

localhost (127.0.0.1) refers to the current computer.

Running

```bash
python manage.py runserver
```

starts a web server on my own computer.

The browser communicates with this local server instead of a remote server.

---

## 4. Port

A port identifies which application should receive incoming requests.

For example:

127.0.0.1:8000

means:

Computer:

127.0.0.1

Application:

Port 8000

The Django development server listens on port 8000 by default.

---

## 5. GET vs POST

GET is used to retrieve resources.

Example:

GET /

↓

Request the homepage.

POST is used to send data to the server.

Example:

POST /chat

↓

Send a user's chat message.

---

## 6. Django Development Server

Running

```bash
python manage.py runserver
```

starts Django's built-in development server.

The server continuously listens for HTTP requests.

When a browser sends a request, Django processes it and returns an HTTP response.

---

# Tasks Completed

- Created a Python virtual environment.
- Installed Django.
- Created the Django project.
- Started the development server.
- Successfully opened:

http://127.0.0.1:8000/

- Observed Django's default welcome page.
- Understood the relationship between Browser, HTTP and Django.

---

# Architecture

Browser

↓

HTTP Request

↓

Django Development Server

↓

HTTP Response

↓

Browser

---

# Problems Encountered

Initially, I thought that Python directly generated web pages.

After today's lesson, I understood that browsers and servers communicate using HTTP.

A web page is the result of a request-response cycle.

---

# Interview Notes

## Question 1

What is the difference between a Browser and a Server?

Answer:

The browser is the client that sends HTTP requests.

The server waits for requests, processes them and returns responses.

---

## Question 2

What is localhost?

Answer:

localhost (127.0.0.1) refers to the current computer.

It allows developers to test web applications locally.

---

## Question 3

Why do we use Port 8000?

Answer:

The port identifies which application should receive incoming requests.

During development, Django listens on port 8000 by default.

---

## Question 4

What is the difference between GET and POST?

Answer:

GET retrieves resources.

POST sends data to the server.

GET is commonly used for loading web pages.

POST is commonly used for submitting forms or chat messages.

---

# Reflection

Today I learned that the Web is fundamentally a conversation between clients and servers.

Rather than simply opening files, browsers continuously communicate with servers using HTTP requests and responses.

This understanding provides the foundation for everything that follows in Django development.

---

# Next Step

Day 02

Learn URL Routing.

Understand how Django decides which Python function should handle each incoming request.
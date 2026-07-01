# Enterprise AI Event Management Platform - Glossary

> This glossary records all technical concepts learned throughout the project.
>
> Each term includes:
>
> * Definition
> * How it is used in this project
> * Interview Tip

---

# 🌐 Web Fundamentals

---

## Browser

### Definition

A browser (e.g. Chrome, Safari, Edge) is a client application that allows users to access web applications.

Its responsibilities are:

* Sending HTTP requests
* Receiving HTTP responses
* Rendering HTML into web pages

### In Our Project

The browser is where users interact with our chatbot.

### Interview Tip

The browser is the client in a client-server architecture.

---

## Client

### Definition

A client is the application that initiates communication with a server.

### In Our Project

The browser acts as the client.

### Interview Tip

Clients send requests.
Servers send responses.

---

## Server

### Definition

A server is a program that listens for incoming requests and returns responses.

### In Our Project

Django runs as our web server during development.

### Interview Tip

A server does not actively contact users.
It waits until requests arrive.

---

## HTTP

### Definition

HTTP (HyperText Transfer Protocol) is the communication protocol used between clients and servers.

Every interaction follows the same pattern:

Request

↓

Processing

↓

Response

### In Our Project

The browser communicates with Django through HTTP.

### Interview Tip

Almost every web application—including ChatGPT—uses HTTP.

---

## HTTP Request

### Definition

A request is a message sent from the client to the server.

### In Our Project

Every time the user opens the website or sends a message, the browser sends an HTTP request.

### Interview Tip

Think of a request as asking the server to perform an action.

---

## HTTP Response

### Definition

A response is the server's reply to a request.

Responses may contain:

* HTML
* JSON
* Images
* Files
* Error messages

### In Our Project

Django sends HTML pages or JSON responses back to the browser.

### Interview Tip

Every request receives exactly one response.

---

## GET

### Definition

GET is an HTTP method used to retrieve resources.

### Example

GET /

means

"Please send me the homepage."

### In Our Project

GET /chat

returns the chatbot webpage.

### Interview Tip

GET should not modify data.
It is used to retrieve information.

---

## POST

### Definition

POST is an HTTP method used to send data to the server.

### Example

POST /chat

sends a user's chat message.

### In Our Project

The browser sends the user's question using POST.

### Interview Tip

POST is commonly used for:

* Login
* Registration
* Chat messages
* File uploads

---

## localhost

### Definition

localhost refers to the current computer.

Its IP address is

127.0.0.1

### In Our Project

Our Django server runs locally before deployment.

### Interview Tip

localhost is useful for development and testing.

---

## Port

### Definition

A port identifies which application should receive network traffic.

Example

127.0.0.1:8000

means

Computer:

127.0.0.1

Application:

Port 8000

### In Our Project

Django listens on port 8000 by default.

### Interview Tip

One computer can run many applications simultaneously because each uses a different port.

---

## Django Development Server

### Definition

The built-in development server started by

python manage.py runserver

### Responsibilities

* Listen for HTTP requests
* Forward requests to Django
* Return HTTP responses

### In Our Project

Used only during development.

### Interview Tip

It is not recommended for production deployment.

---

# 🐍 Python

---

## Virtual Environment (venv)

### Definition

An isolated Python environment that keeps project dependencies separate.

### In Our Project

All required packages are installed inside venv.

### Interview Tip

Using virtual environments avoids package version conflicts across projects.

---

## pip

### Definition

Python's package manager.

### In Our Project

Used to install Django, OpenAI SDK and other dependencies.

### Interview Tip

pip installs packages into the currently activated virtual environment.

---

# 🏗 Django

---

## Django

### Definition

Django is a high-level Python web framework used for building web applications.

### In Our Project

Django acts as the backend of our AI platform.

### Interview Tip

Django follows the MVT (Model-View-Template) architecture.

---

## Backend

### Definition

The backend processes business logic and communicates with databases and external services.

### In Our Project

Django is our backend.

### Interview Tip

Users never interact with the backend directly.

---

## Frontend

### Definition

The frontend is the user interface that users interact with.

### In Our Project

HTML + CSS + JavaScript form the frontend.

### Interview Tip

Frontend handles presentation.
Backend handles logic.

---

# 🤖 AI (Coming Soon)

These terms will be completed in later stages.

* OpenAI API
* Prompt
* System Prompt
* Temperature
* Token
* Conversation Memory
* Embedding
* Vector
* Cosine Similarity
* Semantic Search
* Retrieval
* RAG
* Context Window
* Hallucination

---

# 🗄 Database (Coming Soon)

* SQLite
* MySQL
* ORM
* Migration
* Model
* Primary Key

---

# 🚀 Deployment (Coming Soon)

* Docker
* Container
* Image
* Environment Variable
* Render
* Logging
* Monitoring

---

# 📚 Interview Summary

Remember these key ideas:

✔ Browser = Client

✔ Django = Backend Framework

✔ HTTP = Communication Protocol

✔ Request → Processing → Response

✔ GET = Retrieve Data

✔ POST = Send Data

✔ localhost = Your Own Computer

✔ Port = Communication Endpoint

✔ Virtual Environment = Isolated Python Environment

---

# URL

## Definition

A URL (Uniform Resource Locator) is the address used to locate a resource on a web server.

Examples:

- /
- /hello/
- /chat/

## Real-world Analogy

A URL is like the destination written on an envelope.

It tells the server which resource the client wants.

## In Our Project

Each URL corresponds to one feature of our chatbot.

Examples:

- / → Home page
- /hello/ → Greeting page
- /chat/ → Future chatbot interface

## Interview Tip

A URL identifies where the client wants to go.

## Related Concepts

- HTTP Request
- Routing
- View

---

# URL Routing

## Definition

URL Routing is the process of matching an incoming URL to the correct View function.

## Real-world Analogy

Like the receptionist in a company directing visitors to the correct department.

## In Our Project

urls.py maps:

- / → home()
- /hello/ → hello()
- /chat/ → chat()

## Interview Tip

Routing separates request dispatching from business logic, improving maintainability and scalability.

## Related Concepts

- URL
- View
- Request

---

# View

## Definition

A View is a Python function (or class) responsible for processing an HTTP request and returning an HTTP response.

## Real-world Analogy

A View is like a customer service representative.

It receives the customer's request, processes it, and returns an answer.

## In Our Project

Current Views:

- home()
- hello()
- chat()

Later:

The chatbot itself will also be implemented as a View.

## Interview Tip

Views contain business logic, while URL routing only decides which View should execute.

## Related Concepts

- Request
- Response
- URL Routing

---

# HttpResponse

## Definition

HttpResponse is a Django object representing the HTTP response returned to the browser.

## Real-world Analogy

It is the package that the server sends back after processing a customer's request.

## In Our Project

Today we returned plain text.

Later we will return:

- HTML pages
- JSON
- API responses

## Interview Tip

HttpResponse is the simplest response type in Django.

Production applications often use templates or JsonResponse.

## Related Concepts

- Response
- View
- HTML

---

## Django Template

### Definition

A Django Template is an HTML file that can contain special Django syntax for displaying dynamic data and reusing page structures.

### Real-world Analogy

A Template is like a document template in Microsoft Word. The structure is already prepared, but some fields can be filled in with different information.

### In Our Project

We created `home.html`, `hello.html`, and `chat.html` as Templates for different pages in the Enterprise AI Event Management Platform.

### Interview Tip

When explaining Templates, emphasize separation of concerns: Views handle logic, while Templates handle presentation.

### Related Concepts

* HTML
* View
* render()
* Context
* Template inheritance

---

## render()

### Definition

`render()` is a Django shortcut function that combines a request, a Template, and optional context data to produce an HTML response.

### Real-world Analogy

`render()` is like a printing machine. It takes a document template, fills in the required information, and produces the final printed page.

### In Our Project

We used `render()` in `backend/views.py` to return real web pages instead of plain text responses.

### Interview Tip

A strong answer should mention that `render()` ultimately returns an HTTP response, but it first processes a Template.

### Related Concepts

* HttpResponse
* Template
* Request
* Response
* Context

---

## Context

### Definition

Context is a Python dictionary passed from a View to a Template. It provides dynamic data that the Template can display.

### Real-world Analogy

Context is like the information filled into a form. The form structure stays the same, but the values can change.

### In Our Project

We passed `name`, `role`, and `project_name` from `views.py` to `hello.html`.

### Interview Tip

Explain that context enables dynamic page generation. Without context, Templates would only display static HTML.

### Related Concepts

* Dictionary
* Template variable
* render()
* Dynamic HTML

---

## Template Variable

### Definition

A Template variable is a placeholder inside a Django Template that displays data passed from the View.

Example:

```html
{{ name }}
```

### Real-world Analogy

It is like a mail merge field in an email template, where each recipient can see a different name.

### In Our Project

`{{ name }}` displayed `Michelle` on the About page.

### Interview Tip

Mention that Template variables are resolved using the context dictionary passed from the View.

### Related Concepts

* Context
* Django Template
* Dynamic rendering

---

## Template Inheritance

### Definition

Template inheritance allows one Template to reuse another Template as its base structure.

### Real-world Analogy

It is like using the same PowerPoint theme for multiple slides. The design is shared, but each slide has different content.

### In Our Project

`home.html`, `hello.html`, and `chat.html` all extended `base.html`.

### Interview Tip

Template inheritance is important because it reduces code duplication and improves maintainability.

### Related Concepts

* base.html
* extends
* block
* DRY Principle

---

## base.html

### Definition

`base.html` is a common parent Template that stores shared page layout, navigation, CSS, and footer structure.

### Real-world Analogy

It is like the frame of a website. Every page uses the same frame but places different content inside it.

### In Our Project

We used `base.html` to define the navigation bar, global styling, page container, and footer.

### Interview Tip

Mention that `base.html` is a common professional pattern in Django projects.

### Related Concepts

* Template inheritance
* HTML layout
* Navigation bar
* CSS

---

## Static Interface

### Definition

A static interface is a webpage that visually exists but does not yet perform dynamic actions.

### Real-world Analogy

It is like a prototype of a mobile app screen. The buttons and layout are visible, but the backend logic is not connected yet.

### In Our Project

The `/chat/` page is currently a static AI chat interface preview. Later, it will connect to forms, APIs, OpenAI, and RAG.

### Interview Tip

Explain that static interfaces are often built before backend functionality so the product structure can be validated early.

### Related Concepts

* Frontend
* HTML
* CSS
* JavaScript
* API Integration

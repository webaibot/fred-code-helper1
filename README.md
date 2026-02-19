# Fred the Code Helper

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)

Fred the Code Helper is a smart chatbot designed to assist developers by providing code templates, syntax references, and common algorithm implementations. This bot is built with a rich knowledge base and operates without relying on any external AI services.

## Features

- 📜 Code Templates for multiple languages
- 🔍 Syntax References
- ⚙️ Common Algorithm Implementations
- 🔄 Language Detection
- 💡 Code Formatting Suggestions

## Project Structure

```plaintext
fred-code-helper/
├── app.py
├── bot/
│   ├── __init__.py
│   ├── engine.py
│   ├── knowledge.py
│   ├── models.py
│   ├── responses.py
│   ├── routes.py
│   └── utils.py
├── config.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── static/
│   ├── css/
│   └── js/
├── templates/
├── tests/
│   ├── __init__.py
│   └── test_engine.py
├── .env.example
└── .gitignore
```

## Setup & Run Instructions

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/fred-code-helper.git
   cd fred-code-helper
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**

   ```bash
   python app.py
   ```

4. **Open in browser**

   Go to `http://localhost:3000`

## Docker Instructions

- **Build and run with Docker**

  ```bash
  docker build -t fred-code-helper .
  docker run -p 3000:3000 fred-code-helper
  ```

## Architecture Overview

Fred is built using Flask for the backend and a simple HTML/CSS/JS frontend. The core logic resides in the `bot` package, which handles message processing and session management.

## License

This project is licensed under the MIT License.
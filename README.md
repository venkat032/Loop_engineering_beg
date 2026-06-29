# Loop Engineering 🔁

A self-improving AI answer engine powered by OpenAI's GPT-5. It uses an **agentic feedback loop** — iteratively generating, scoring, and refining answers until they reach a target quality score or hit the maximum iteration limit.

---

## How It Works

```
User Question
     │
     ▼
┌─────────────────────────────────┐
│  1. Generate Answer (GPT-5)     │
│  2. Score Answer   (GPT-5)      │◄──────┐
│  3. Extract score + feedback    │       │
│     ┌────────────────────────── │       │
│     │ score >= 90?              │       │
│     └──── YES ──► Return ────── │       │
│          │                      │       │
│          NO ─────────────────── │───────┘  (improve using feedback)
└─────────────────────────────────┘
         Max 5 iterations
```

Each iteration:
1. **Generates** an answer (or improves the previous one using feedback)
2. **Evaluates** the answer with a strict AI reviewer (score 0–100)
3. **Stops early** if the score reaches ≥ 90
4. Returns all iterations + the final polished answer

---

## Tech Stack

| Layer        | Technology                  |
|--------------|-----------------------------|
| Backend API  | FastAPI                     |
| AI Model     | OpenAI GPT-5 (`gpt-5`)      |
| Templating   | Jinja2                      |
| Frontend     | HTML + CSS + Vanilla JS     |
| Config       | python-dotenv               |
| Server       | Uvicorn (ASGI)              |

---

## Project Structure

```
Loop_engineering_beg/
├── main.py              # FastAPI app — API routes & loop logic
├── demo.py              # Standalone CLI demo of the feedback loop
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── .gitignore           # Git ignore rules
├── templates/
│   └── index.html       # Web UI template
└── static/
    ├── style.css        # Stylesheet
    └── script.js        # Frontend JS
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/loop-engineering.git
cd loop-engineering
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

```bash
cp .env.example .env
```

Open `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

> Get your API key from [platform.openai.com/api-keys](https://platform.openai.com/api-keys)

### 5. Run the app

```bash
uvicorn main:app --reload
```

Open your browser at **http://localhost:8000**

---

## API Reference

### `GET /`
Serves the web UI.

---

### `POST /generate`

Runs the feedback loop for a given question.

**Request Body:**
```json
{
  "question": "What is quantum computing?"
}
```

**Response:**
```json
{
  "iterations": [
    {
      "iteration": 1,
      "score": 72,
      "feedback": "The answer is correct but lacks depth on qubit superposition."
    },
    {
      "iteration": 2,
      "score": 91,
      "feedback": "Excellent, comprehensive coverage."
    }
  ],
  "final_answer": "Quantum computing is..."
}
```

---

## CLI Demo

To run the feedback loop in the terminal without the web server:

```bash
python demo.py
```

Edit the `question` variable inside `demo.py` to change the input question.

---

## Configuration

| Variable         | Default | Description                            |
|------------------|---------|----------------------------------------|
| `TARGET_SCORE`   | `90`    | Minimum score to stop the loop early   |
| `MAX_ITERATIONS` | `5`     | Maximum number of improvement attempts |

These can be changed directly in `main.py` or `demo.py`.

---

## License

MIT License — feel free to fork, modify, and build on top of this project.

# Full Stack Roadmap (Python + React)

This roadmap is focused on modern full stack development using:

* Python backend
* React frontend
* Vite
* FastAPI
* PostgreSQL
* Real-world tools companies actually use

## Stack Overview

### Frontend
* React
* Vite
* Tailwind CSS

### Backend
* FastAPI
* PostgreSQL

### Tools
* Docker
* Git
* Redis

---

## Phase 1 — Programming Foundations (2–4 weeks)

Before full stack, learn coding fundamentals.

### Learn Python Basics
* variables
* loops
* functions
* lists/dictionaries
* classes
* file handling
* error handling

### Example
```python
def greet(name):
    return f"Hello {name}"

print(greet("Madi"))
```

### Projects
* calculator
* quiz app
* todo CLI app

### Resources
* [Python Official Tutorial](https://docs.python.org/3/tutorial/)
* [freeCodeCamp Python](https://www.freecodecamp.org/learn/scientific-computing-with-python/)

---

## Phase 2 — Web Fundamentals (1–2 weeks)

You must understand how the web works.

### Learn
* HTML
* CSS
* JavaScript basics
* HTTP
* APIs
* JSON
* client/server

### HTML + CSS
Learn:
* flexbox
* grid
* responsive layouts

### Practice Projects
* landing page
* portfolio page

---

## Phase 3 — JavaScript Properly (2–4 weeks)

Before React.

### Learn
* variables
* arrays
* objects
* functions
* DOM
* async/await
* fetch API

### Example
```javascript
async function getData() {
  const response = await fetch("https://api.example.com");
  const data = await response.json();

  console.log(data);
}
```

### Projects
* weather app
* notes app
* simple dashboard

### Resources
* [JavaScript.info](https://javascript.info/)

---

## Phase 4 — React + Vite (4–6 weeks)

Now frontend becomes real.

### Setup
Install:
* Node.js
* npm

Create app:
```bash
npm create vite@latest
```

Choose:
* React
* JavaScript or TypeScript

### Learn
* components
* props
* state
* hooks
* routing
* forms
* API requests

### Important Hooks
* `useState`
* `useEffect`

### Example
```jsx
function App() {
  const [count, setCount] = useState(0);

  return (
    <button onClick={() => setCount(count + 1)}>
      {count}
    </button>
  );
}
```

### Use
* React Router
* Axios

---

## Phase 5 — Styling Modern Apps (2–3 weeks)

### Tailwind CSS

**Why:**
* fast
* modern
* industry standard for startups

**Learn:**
* utility classes
* responsive design
* layouts
* dark mode

**Build:**
* dashboard UI
* cards
* navigation
* modals

**Official:** [Tailwind CSS](https://tailwindcss.com/)

---

## Phase 6 — Backend with FastAPI (4–6 weeks)

Now backend.

### Learn
* routes
* request/response
* validation
* CRUD
* authentication
* JWT
* middleware

### Example
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "hello"}
```

### Run
```bash
uvicorn main:app --reload
```

### Learn Also
* Pydantic
* async functions
* API design

### Official
* [FastAPI Docs](https://fastapi.tiangolo.com/)

---

## Phase 7 — Databases (3–4 weeks)

Learn SQL properly.

### Start With
* SQLite

### Then Move To
* PostgreSQL

### Learn
* SELECT
* INSERT
* UPDATE
* DELETE
* JOIN
* indexes
* relations

### Then Connect FastAPI to PostgreSQL

Use:
* SQLAlchemy
* Alembic

### Practice
* auth system
* blog DB
* ecommerce tables

---

## Phase 8 — Full Stack Connection (2–3 weeks)

Now combine frontend + backend.

### How It Works
* React frontend sends requests
* FastAPI backend processes logic
* PostgreSQL stores data

### Learn
* CORS
* authentication flow
* protected routes
* cookies vs JWT

### Build
* login system
* task app
* notes app

---

## Phase 9 — Real Full Stack Projects (4–8 weeks)

THIS is where you become good.

### Beginner Projects
* Todo app
* Weather dashboard
* Notes app

### Intermediate Projects
* Blog platform
* Chat app
* Expense tracker
* URL shortener

### Advanced Projects
* Ecommerce app
* AI SaaS
* Social media clone
* Real-time chat
* Learning platform

---

## Phase 10 — Git + GitHub (1 week)

Mandatory.

### Learn
* commits
* branches
* pull requests
* merge conflicts

### Use
* [GitHub](https://github.com/)

---

## Phase 11 — Deployment (2–3 weeks)

Learn how real apps go online.

### Frontend Deployment
* [Vercel](https://vercel.com/)

### Backend Deployment
* [Railway](https://railway.app/)
* [Render](https://render.com/)

### Learn
* environment variables
* production builds
* domains
* HTTPS

---

## Phase 12 — Advanced Modern Stack (Ongoing)

After basics:

### TypeScript
Very important for React jobs.

### Docker
Containerization.

Example:
```dockerfile
FROM python:3.12
```

### Redis
Caching + sessions.

### WebSockets
For:
* chat apps
* live notifications
* multiplayer

---

## Recommended Modern Stack (2026)

### Frontend
* React
* Vite
* Tailwind
* TypeScript

### Backend
* FastAPI
* PostgreSQL
* SQLAlchemy

### DevOps
* Docker
* GitHub Actions

---

## What To Avoid

Do NOT:
* tutorial binge
* switch frameworks constantly
* learn 5 backend languages at once
* spend months "preparing"

**Build things early.**

---

## Best Learning Style

**Best ratio:**
* 20% tutorials
* 80% building

**For every topic:**

1. Learn basics
2. Build mini-project
3. Break it
4. Fix it
5. Improve it

---

## Realistic Timeline

If consistent:

### 1–2 months
* solid Python
* JS basics
* simple React apps

### 3–5 months
* full CRUD apps
* APIs
* auth systems

### 6–9 months
* real portfolio projects
* deployment
* internship-ready

### 1+ year
* advanced full stack developer level

---

## Suggested Learning Order

1. Python basics (Phase 1)
2. HTML/CSS (Phase 2)
3. JavaScript (Phase 3)
4. React + Vite (Phase 4)
5. Tailwind CSS (Phase 5)
6. FastAPI (Phase 6)
7. PostgreSQL (Phase 7)
8. Full stack projects (Phase 9)
9. Docker (Phase 12)
10. TypeScript (Phase 12)

---

## First Serious Full Stack Project

### "Student Productivity Platform"

**Features:**
* accounts
* login/register
* tasks
* notes
* deadlines
* dark mode
* dashboard
* API backend
* PostgreSQL database

**Frontend:**
* React + Vite + Tailwind

**Backend:**
* FastAPI

**Why this project:**
This single project teaches almost everything important for full stack development.

---

## Progress Tracker

Mark your progress as you complete each phase:

- [ ] Phase 1 — Programming Foundations
- [ ] Phase 2 — Web Fundamentals
- [ ] Phase 3 — JavaScript Properly
- [ ] Phase 4 — React + Vite
- [ ] Phase 5 — Styling Modern Apps
- [ ] Phase 6 — Backend with FastAPI
- [ ] Phase 7 — Databases
- [ ] Phase 8 — Full Stack Connection
- [ ] Phase 9 — Real Full Stack Projects
- [ ] Phase 10 — Git + GitHub
- [ ] Phase 11 — Deployment
- [ ] Phase 12 — Advanced Modern Stack

---

## Getting Started Today

**Start with Phase 1** if you're new to programming. Follow the phases in order for best results.

Good luck! 🚀

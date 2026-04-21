# DB Schema Generator - Full Stack Application

AI-powered database schema generation with multi-agent review system. Generate production-grade SQL schemas with design, performance, and security reviews.

## 📋 Quick Start

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your OpenAI API key

# Run server
python main.py
```

Server: `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

App: `http://localhost:5173`

## 📁 Project Structure

```
db-schema-generator/
├── backend/
│   ├── app/
│   │   ├── api/          # API routes
│   │   ├── agents/       # LangGraph agents & orchestration
│   │   ├── core/         # Configuration & constants
│   │   ├── schemas/      # Pydantic models
│   │   └── utils/        # Validation utilities
│   ├── main.py           # Entry point
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── frontend/
│   ├── src/
│   │   ├── components/   # Reusable UI components
│   │   ├── hooks/        # Custom React hooks
│   │   ├── services/     # API communication
│   │   ├── types/        # TypeScript definitions
│   │   ├── pages/        # Page components
│   │   └── main.tsx      # Entry point
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   ├── .env.example
│   └── README.md
│
└── README.md (this file)
```

## 🎯 Features

### Frontend
- ✨ React 18 with TypeScript
- ⚡ Vite for fast development
- 🎨 Tailwind CSS styling
- 📡 Centralized API service
- 🪝 Custom hooks for state management
- 🔄 Component-based architecture
- 🎭 Smooth animations with Framer Motion

### Backend
- 🚀 FastAPI for high performance
- 🤖 Multi-agent LLM system
- 📊 LangGraph workflow orchestration
- ✅ SQLite schema validation
- 🔄 Iterative refinement loop
- 📝 Type-safe Pydantic models
- 🔐 CORS configuration

## 🔄 Workflow

```
User Input
    ↓
Generator (LLM creates schema)
    ↓
3 Parallel Reviewers:
  • Design Review (normalization, structure)
  • Performance Review (indexing, optimization)
  • Security Review (PII, compliance)
    ↓
Aggregate Feedback
    ↓
Quality Score ≥ 8.5? ──No→ Max Iterations? ──No→ Loop Back
                      ↓                        ↓
                      Yes                      Yes
                      ↓                        ↓
                    Done ←────────────────────┘
```

## 📡 API Reference

### Generate Schema
```bash
curl -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{"input":"E-commerce with users, products, orders"}'
```

Response:
```json
{
  "schema": "CREATE TABLE ...",
  "feedback": "Consider adding indexes...",
  "score": 8.5
}
```

### Health Check
```bash
curl http://localhost:8000/health
```

## 🔧 Configuration

### Backend (.env)
```env
OPENAI_API_KEY=your-key-here
OPENAI_MODEL=gpt-4o-mini
MAX_ITERATIONS=3
SCORE_THRESHOLD=8.5
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

### Frontend (.env)
```env
REACT_APP_API_URL=http://localhost:8000
```

## 🏗️ Architecture Highlights

### Modular Components
Each React component has a single responsibility:
- `InputForm` - User input handling
- `SchemaDisplay` - Schema visualization
- `FeedbackDisplay` - Feedback & scoring

### Reusable Hooks
- `useSchemaGenerator` - Manages all generation logic

### API Service Layer
- Centralized HTTP communication
- Error handling
- Configurable base URL

### Multi-Agent Backend
- **Generator** - Creates schemas
- **Reviewers** - Design, Performance, Security experts
- **Orchestrator** - Manages workflow with LangGraph

### Type Safety
- Full TypeScript coverage (frontend)
- Pydantic models (backend)
- Clear API contracts

## 🚀 Development

### Frontend Development
```bash
cd frontend
npm run dev          # Start dev server
npm run build        # Production build
npm run type-check   # Type checking
npm run lint         # Linting
```

### Backend Development
```bash
cd backend
python main.py       # Run with auto-reload
```

## 📦 Dependencies

### Frontend
- react 18.2.0
- typescript 5.2.2
- vite 5.0.8
- framer-motion 10.16.4
- tailwind CSS

### Backend
- fastapi 0.109.0
- pydantic 2.5.0
- langchain 0.1.0
- langgraph 0.0.8
- openai 1.3.0
- python-dotenv 1.0.0

## 🔌 Integration Points

### Frontend → Backend
- POST `/run` - Generate schema
- GET `/health` - Health check

### Environment Communication
- Frontend: `REACT_APP_API_URL`
- Backend: `ALLOWED_ORIGINS`

## 💡 Best Practices

### Frontend
- Use custom hooks for logic extraction
- Keep components focused and small
- Centralize API communication
- Use TypeScript for type safety

### Backend
- Use Pydantic for validation
- Separate concerns (agents, routes, config)
- Environment-based configuration
- Comprehensive error handling

## 🤝 Contributing

1. Follow the folder structure
2. Use type hints (TypeScript/Python)
3. Write clear component/function names
4. Document public APIs

## 📚 Additional Resources

- [Frontend README](./frontend/README.md)
- [Backend README](./backend/README.md)
- [FastAPI Docs](http://localhost:8000/docs)
- [React Documentation](https://react.dev)
- [LangGraph Documentation](https://python.langchain.com/docs/langgraph)

## 📄 License

MIT

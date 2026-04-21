# Development Guide

A comprehensive guide for working with the DB Schema Generator codebase.

## Table of Contents

1. [Project Structure](#project-structure)
2. [Getting Started](#getting-started)
3. [Frontend Development](#frontend-development)
4. [Backend Development](#backend-development)
5. [Architecture Decisions](#architecture-decisions)
6. [Common Tasks](#common-tasks)
7. [Troubleshooting](#troubleshooting)

## Project Structure

### Frontend Architecture

```
frontend/
├── src/
│   ├── components/
│   │   ├── ui/                    # Base UI components
│   │   ├── InputForm.tsx          # ✅ Isolated input logic
│   │   ├── SchemaDisplay.tsx      # ✅ Isolated display logic
│   │   └── FeedbackDisplay.tsx    # ✅ Isolated feedback logic
│   ├── hooks/
│   │   └── useSchemaGenerator.ts  # ✅ All business logic here
│   ├── services/
│   │   └── api.ts                 # ✅ Centralized API calls
│   ├── types/
│   │   └── index.ts               # ✅ Type definitions
│   ├── pages/
│   │   └── App.tsx                # ✅ Page orchestration
│   └── main.tsx
```

**Key Principles:**
- **Separation of Concerns**: Each component has one responsibility
- **Custom Hooks**: All business logic in `useSchemaGenerator`
- **Centralized API**: All HTTP requests through `api.ts`
- **Type Safety**: Full TypeScript coverage

### Backend Architecture

```
backend/
├── app/
│   ├── api/
│   │   └── routes.py              # ✅ API endpoints only
│   ├── agents/
│   │   ├── generator.py           # ✅ Schema generation
│   │   ├── reviewers.py           # ✅ Multi-agent review factory
│   │   └── orchestrator.py        # ✅ LangGraph workflow
│   ├── core/
│   │   ├── config.py              # ✅ Environment-based config
│   │   └── constants.py           # ✅ Prompts and constants
│   ├── schemas/
│   │   └── models.py              # ✅ Pydantic models
│   ├── utils/
│   │   └── validators.py          # ✅ SQL validation
│   └── __init__.py
└── main.py                         # ✅ Application entry
```

**Key Principles:**
- **Layered Architecture**: Clear separation between API, business logic, and utilities
- **Configuration Management**: All settings in `config.py`
- **Type Safety**: Pydantic models for all I/O
- **Reusability**: Factory pattern for reviewers

## Getting Started

### Quick Start (Windows)

```bash
# Run setup script
setup.bat

# In terminal 1: Backend
cd backend
venv\Scripts\activate
python main.py

# In terminal 2: Frontend
cd frontend
npm run dev
```

### Quick Start (macOS/Linux)

```bash
# Run setup script
bash setup.sh

# In terminal 1: Backend
cd backend
source venv/bin/activate
python main.py

# In terminal 2: Frontend
cd frontend
npm run dev
```

## Frontend Development

### Adding a New Component

**Step 1**: Create the component file

```typescript
// src/components/NewComponent.tsx
import React from "react";

interface NewComponentProps {
  data: string;
  onAction: () => void;
}

export const NewComponent: React.FC<NewComponentProps> = ({
  data,
  onAction,
}) => {
  return (
    <div>
      {data}
      <button onClick={onAction}>Action</button>
    </div>
  );
};
```

**Step 2**: Use in a page

```typescript
import { NewComponent } from "@/components/NewComponent";

export default function App() {
  return <NewComponent data="test" onAction={() => {}} />;
}
```

### Adding a New Hook

**Step 1**: Create the hook

```typescript
// src/hooks/useMyHook.ts
import { useState, useCallback } from "react";

export function useMyHook() {
  const [state, setState] = useState("");

  const action = useCallback(() => {
    setState("new value");
  }, []);

  return { state, action };
}
```

**Step 2**: Use in a component

```typescript
import { useMyHook } from "@/hooks/useMyHook";

export const MyComponent = () => {
  const { state, action } = useMyHook();
  return <button onClick={action}>{state}</button>;
};
```

### Adding a New API Endpoint

**Step 1**: Update `src/services/api.ts`

```typescript
async getNewData(param: string): Promise<Data> {
  const response = await fetch(`${this.baseUrl}/new-endpoint/${param}`);
  if (!response.ok) throw new Error("Failed");
  return response.json();
}
```

**Step 2**: Use in a hook or component

```typescript
const data = await apiService.getNewData("value");
```

### Type Safety Best Practices

1. **Always define interfaces/types** before using:
   ```typescript
   interface MyData {
     id: string;
     name: string;
   }
   ```

2. **Use generics for reusable components**:
   ```typescript
   interface CardProps<T> {
     data: T;
     render: (item: T) => React.ReactNode;
   }
   ```

3. **Type hook returns explicitly**:
   ```typescript
   export function useMyHook(): UseMyHookReturn {
     // ...
   }
   ```

## Backend Development

### Adding a New Reviewer

**Step 1**: Update `REVIEWERS_CONFIG` in `app/core/constants.py`

```python
REVIEWERS_CONFIG: Dict[str, Dict[str, str]] = {
    "compliance": {
        "role": "Compliance Officer",
        "focus": "regulatory requirements and standards",
    },
    # ... existing reviewers
}
```

**Step 2**: Update the orchestrator to use it (automatic via factory)

The reviewer is now available! No other changes needed.

### Adding a New API Endpoint

**Step 1**: Create the route in `app/api/routes.py`

```python
@router.get("/new-endpoint/{param}")
async def new_endpoint(param: str) -> ResponseModel:
    """Endpoint description"""
    try:
        result = await process_data(param)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

**Step 2**: Add Pydantic models in `app/schemas/models.py`

```python
class ResponseModel(BaseModel):
    data: str
    status: str
```

### Configuration Best Practices

1. **All settings in `config.py`**:
   ```python
   # Good ✅
   from app.core.config import settings
   model = settings.OPENAI_MODEL
   
   # Bad ❌
   model = os.getenv("OPENAI_MODEL")
   ```

2. **Validate settings on startup**:
   ```python
   settings.validate()  # Called in main.py
   ```

3. **Use environment variables**:
   ```python
   OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
   ```

### Agent Development Pattern

**For new agents, follow this pattern:**

```python
# Step 1: Define agent class
class MyAgent:
    def __init__(self):
        self.llm = ChatOpenAI(...)
        self.prompt = ChatPromptTemplate.from_messages(...)

    def execute(self, input_data: str) -> str:
        messages = self.prompt.format_messages(input=input_data)
        response = self.llm.invoke(messages)
        return response.content

# Step 2: Add to orchestrator
builder.add_node("my_agent", my_agent_function)
builder.add_edge("previous", "my_agent")
```

## Architecture Decisions

### Why Separation of Frontend/Backend?

1. **Independent Scaling**: Backend can scale independently
2. **Reusability**: Backend can serve multiple frontends
3. **Technology Flexibility**: Each can use best-suited tech
4. **Team Separation**: Teams can work independently

### Why React Hooks for State?

1. **Modern React**: Hooks are the current best practice
2. **Reusability**: Custom hooks extract logic
3. **Simplicity**: No complex state management needed
4. **Performance**: Hooks optimize re-renders

### Why LangGraph for Orchestration?

1. **Workflow Clarity**: Graph visualization is clear
2. **Conditional Logic**: Nodes and edges handle complex flows
3. **Parallelization**: Multiple reviewers run in parallel
4. **Maintainability**: Easy to add/modify agents

### Why Multi-Agent System?

1. **Specialized Expertise**: Each agent has specific focus
2. **Comprehensive Review**: Multiple perspectives
3. **Scalability**: Easy to add new reviewer roles
4. **Transparency**: Clear what each reviewer checks

## Common Tasks

### Running Tests

**Frontend:**
```bash
cd frontend
npm run type-check  # Type checking
npm run lint        # Linting
```

**Backend:**
```bash
cd backend
# Add pytest to requirements.txt first
pytest
```

### Debugging

**Frontend (VS Code):**
1. Install "Debugger for Chrome" extension
2. Set breakpoints in VS Code
3. Run dev server: `npm run dev`
4. Press F5 to start debugging

**Backend (VS Code):**
1. Install "Python" extension
2. Set breakpoints in VS Code
3. Add `.vscode/launch.json`:
   ```json
   {
     "version": "0.2.0",
     "configurations": [
       {
         "name": "Python",
         "type": "python",
         "request": "launch",
         "program": "${workspaceFolder}/backend/main.py",
         "console": "integratedTerminal"
       }
     ]
   }
   ```

### Building for Production

**Frontend:**
```bash
cd frontend
npm run build          # Creates dist/
# Deploy dist/ to CDN or static hosting
```

**Backend:**
```bash
cd backend
# Using Docker:
docker build -t schema-generator .
docker run -p 8000:8000 schema-generator
```

### Environment Configuration

**Development (.env):**
```env
OPENAI_MODEL=gpt-4o-mini
DEBUG=True
```

**Production (.env):**
```env
OPENAI_MODEL=gpt-4
DEBUG=False
ALLOWED_ORIGINS=https://yourdomam.com
```

## Troubleshooting

### Frontend Issues

**Port 5173 already in use:**
```bash
# Kill the process on macOS/Linux
lsof -i :5173 | grep LISTEN | awk '{print $2}' | xargs kill -9

# Or specify different port
npm run dev -- --port 3000
```

**API calls failing:**
- Check `REACT_APP_API_URL` in `.env`
- Verify backend is running
- Check browser console for CORS errors

**TypeScript errors:**
```bash
npm run type-check
# Fix errors or use // @ts-ignore if intentional
```

### Backend Issues

**OpenAI API key not found:**
```bash
# Create .env file
cp .env.example .env
# Add your key
OPENAI_API_KEY=sk-...
```

**Port 8000 already in use:**
```bash
# Change in .env
PORT=8001
```

**Schema generation timeout:**
- Increase `MAX_ITERATIONS` in `.env`
- Check OpenAI API quota
- Use cheaper model (`gpt-3.5-turbo`)

### CORS Issues

If frontend can't reach backend:

**In backend `main.py`**, verify CORS is configured:
```python
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
```

Then in frontend `.env`:
```env
REACT_APP_API_URL=http://localhost:8000
```

### Performance Issues

**Frontend:**
- Check DevTools Performance tab
- Look for unnecessary re-renders
- Use React DevTools Profiler

**Backend:**
- Check LLM response time (usually 5-30 seconds)
- Monitor token usage
- Use cheaper/faster LLM model

## Resources

- [React Hooks Documentation](https://react.dev/reference/react)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [LangGraph Documentation](https://python.langchain.com/docs/langgraph)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

---

**Last Updated**: 2024
**Version**: 1.0.0

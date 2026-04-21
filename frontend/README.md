# Frontend - DB Schema Generator

Production-ready React frontend with TypeScript, Vite, and Tailwind CSS.

## Features

- ⚡ **Vite** - Lightning-fast development and build
- 🎯 **React 18** - Latest React with hooks
- 📘 **TypeScript** - Type-safe code
- 🎨 **Tailwind CSS** - Utility-first styling
- 🔄 **Custom Hooks** - Reusable logic with `useSchemaGenerator`
- 🎭 **Component Architecture** - Modular, reusable components
- 📡 **API Service** - Centralized API communication
- ✨ **Framer Motion** - Smooth animations

## Project Structure

```
frontend/
├── src/
│   ├── components/          # Reusable UI components
│   │   ├── ui/             # Base UI components (Button, Card, etc.)
│   │   ├── InputForm.tsx    # Input form component
│   │   ├── SchemaDisplay.tsx # Schema display component
│   │   └── FeedbackDisplay.tsx # Feedback component
│   ├── hooks/              # Custom React hooks
│   │   └── useSchemaGenerator.ts
│   ├── services/           # API communication
│   │   └── api.ts
│   ├── types/              # TypeScript definitions
│   │   └── index.ts
│   ├── pages/              # Page components
│   │   └── App.tsx
│   ├── main.tsx            # Entry point
│   └── index.css           # Global styles
├── package.json
├── tsconfig.json
├── vite.config.ts
└── .env.example
```

## Installation

```bash
cd frontend
npm install
```

## Development

```bash
npm run dev
```

Server runs at `http://localhost:5173`

## Build

```bash
npm run build
```

## Environment Variables

Create `.env` from `.env.example`:

```bash
REACT_APP_API_URL=http://localhost:8000
```

## Key Components

### `useSchemaGenerator` Hook
Manages all schema generation state and logic:
- Input state management
- API calls
- Error handling
- Loading states

### `InputForm` Component
Reusable input form with:
- Textarea input
- Loading state
- Error display
- Keyboard shortcuts (Ctrl+Enter)

### `SchemaDisplay` Component
Animated schema display with:
- Copy-to-clipboard
- Syntax highlighting
- Scroll support for large schemas

### `FeedbackDisplay` Component
Feedback visualization with:
- Score progress bar
- Color-coded scoring
- Formatted suggestions

## Type Safety

All components are fully typed with TypeScript. Key types:

- `SchemaGeneratorRequest` - API request
- `SchemaGeneratorResponse` - API response
- `LoadingState` - Loading/error state
- `ReviewResult` - Reviewer output

## Styling

Uses Tailwind CSS for styling. Customize in `src/index.css`.

## Performance Optimization

- Component-level code splitting
- Lazy loading with React.lazy()
- Optimized re-renders
- Memoized callbacks in hooks

## Contributing

Follow the component structure and use TypeScript for all new components.

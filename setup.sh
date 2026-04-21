#!/bin/bash
# Development setup script

echo "🚀 Setting up DB Schema Generator..."

# Backend setup
echo "📦 Setting up backend..."
cd backend
python -m venv venv
source venv/Scripts/activate 2>/dev/null || source venv/bin/activate
pip install -r requirements.txt

# Check for .env file
if [ ! -f .env ]; then
  echo "⚠️  Creating .env from .env.example"
  cp .env.example .env
  echo "❗ Please update .env with your OpenAI API key"
fi

cd ..

# Frontend setup
echo "📦 Setting up frontend..."
cd frontend
npm install

# Check for .env file
if [ ! -f .env ]; then
  echo "⚠️  Creating .env from .env.example"
  cp .env.example .env
fi

cd ..

echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Update backend/.env with your OpenAI API key"
echo "2. Backend: cd backend && python main.py"
echo "3. Frontend: cd frontend && npm run dev"
echo ""

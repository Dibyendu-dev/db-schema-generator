@echo off
REM Development setup script for Windows

echo Setting up DB Schema Generator...

REM Backend setup
echo.
echo Setting up backend...
cd backend
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt

REM Check for .env file
if not exist .env (
  echo Creating .env from .env.example
  copy .env.example .env
  echo Please update .env with your OpenAI API key
)

cd ..

REM Frontend setup
echo.
echo Setting up frontend...
cd frontend
call npm install

REM Check for .env file
if not exist .env (
  echo Creating .env from .env.example
  copy .env.example .env
)

cd ..

echo.
echo Setup complete!
echo.
echo Next steps:
echo 1. Update backend\.env with your OpenAI API key
echo 2. Backend: cd backend ^&^& python main.py
echo 3. Frontend: cd frontend ^&^& npm run dev
echo.

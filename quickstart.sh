#!/bin/bash

# Quick Start Script for Syntax Typing Fluency Platform

set -e

echo "=== Syntax - Programming Typing Fluency Platform ==="
echo ""

# Check if we're in the right directory
if [ ! -f "docker-compose.yml" ]; then
    echo "Error: Must run from project root"
    exit 1
fi

# Backend setup
echo "📦 Setting up backend..."
cd backend

if [ -d ".venv" ]; then
    echo "✓ Virtual environment found"
else
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

source .venv/bin/activate

echo "Installing dependencies..."
pip install -q -r requirements.txt

echo "✓ Backend ready"
cd ..

# Frontend setup
echo ""
echo "📦 Setting up frontend..."
cd frontend

if [ -d "node_modules" ]; then
    echo "✓ Node modules found"
else
    echo "Installing dependencies..."
    npm install
fi

echo "✓ Frontend ready"
cd ..

echo ""
echo "=== Setup Complete ==="
echo ""
echo "To start the application:"
echo ""
echo "Backend:  cd backend && source .venv/bin/activate && uvicorn app.main:app --reload"
echo "Frontend: cd frontend && npm run dev"
echo ""
echo "Then open: http://localhost:5173"
echo ""


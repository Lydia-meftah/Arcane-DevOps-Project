# Arcane DevOps Project

This project is a **Flask-based Web Application** with MongoDB, featuring CRUD operations for **Hextech Items** from Arcane.

## Features
- 🛠️ **Create, Read, Update, Delete (CRUD)**
- 🛡️ **Health Check Endpoint**
- 🔬 **Unit Tests**
- 🚀 **CI/CD Pipeline with GitHub Actions**

## Setup & Run
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Start MongoDB (if using Docker):
   ```
   docker run -d -p 27017:27017 --name mongo mongo
   ```
3. Run the application:
   ```
   python app.py
   ```
4. Run tests:
   ```
   python -m unittest discover
   ```

## CI/CD
- On every push or pull request, GitHub Actions will **automatically test the project**.

Enjoy coding like an Arcane Engineer! ⚡

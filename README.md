# Arcane DevOps Project

![CI](https://github.com/Lydia-meftah/Arcane-DevOps-Project/actions/workflows/ci.yml/badge.svg)

A small Flask API with MongoDB that manages a list of Hextech items, from the series Arcane. It has unit tests that run on GitHub Actions.

## Project structure
```
arcane_devops_project/
  app.py            # Flask app + routes (CRUD on /items, /health)
  requirements.txt  # dependencies
  test_app.py       # unit tests
```

## API
| Method | Route            | Description                             |
|--------|------------------|-----------------------------------------|
| GET    | `/`              | Welcome message                         |
| POST   | `/items`         | Create an item (JSON `name` required)   |
| GET    | `/items`         | List all items                          |
| PUT    | `/items/<name>`  | Update an item by name                  |
| DELETE | `/items/<name>`  | Delete an item by name                  |
| GET    | `/health`        | Health check (`{"status":"healthy"}`)   |

## Quickstart
```bash
git clone https://github.com/Lydia-meftah/Arcane-DevOps-Project.git
cd Arcane-DevOps-Project/arcane_devops_project

pip install -r requirements.txt

# start MongoDB (Docker)
docker run -d -p 27017:27017 --name mongo mongo

# run the API (http://localhost:5000)
python app.py
```
Point the app at another database with `MONGO_URI`, e.g.
`export MONGO_URI="mongodb://user:pass@host:27017/"`.

## Tests
```bash
cd arcane_devops_project
python -m unittest discover
```

## CI
Every push and pull request runs the test suite via GitHub Actions
(`.github/workflows/ci.yml`).

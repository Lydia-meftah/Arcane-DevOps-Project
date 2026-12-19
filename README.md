# Arcane DevOps Project

A small but production-minded **Flask REST API** backed by **MongoDB**, exposing full
**CRUD** over a collection of *Hextech items* (an Arcane-themed sample domain).
Built to show clean app structure, automated tests, config-by-env, and CI.

![CI](https://github.com/Lydia-meftah/Arcane-DevOps-Project/actions/workflows/ci.yml/badge.svg)

**Author:** Lydia Meftah - MSc Data Engineering & Applied AI (DSTI)

## What this project demonstrates
- REST API design with Flask (full CRUD + a `/health` endpoint)
- Talking to a NoSQL store (MongoDB) from Python via PyMongo
- Configuration by environment variable (`MONGO_URI`) - local or container
- Automated unit tests (`unittest`)
- Continuous integration on every push / PR (GitHub Actions)

## Tech stack
Python - Flask - MongoDB - PyMongo - unittest - Docker (MongoDB) - GitHub Actions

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

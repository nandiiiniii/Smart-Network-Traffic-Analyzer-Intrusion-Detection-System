# GitHub Ready Upload Guide

The SNTA-IDS project files are ready to publish from this folder.

## Recommended Files to Commit

Commit these project paths:

```text
.github/
.env.example
.gitattributes
.gitignore
SECURITY.md
LICENSE
README.md
GITHUB_READY_FILES.md
Dockerfile
docker-compose.yml
docker-compose.prod.yml
alembic.ini
pyproject.toml
requirements.txt
package.json
backend/
frontend/
ml/
tests/
docker/
docs/
scripts/
```

## Do Not Commit

These are local or unrelated files and should stay out of the GitHub project unless you intentionally want them:

```text
.env
.venv/
snta_ids.db
node_modules/
frontend/node_modules/
ml/datasets/*
ml/saved_models/*
i.py
index.html
script.js
styles.css
SE.docx
```

## First Commit

```bash
git init
git add .github .env.example .gitattributes .gitignore SECURITY.md LICENSE README.md GITHUB_READY_FILES.md Dockerfile docker-compose.yml docker-compose.prod.yml alembic.ini pyproject.toml requirements.txt package.json backend frontend ml tests docker docs scripts
git commit -m "feat: build enterprise snta ids platform"
```

## Push to GitHub

```bash
git branch -M main
git remote add origin https://github.com/<your-username>/snta-ids.git
git push -u origin main
```

## Local Smoke Run

```bash
cp .env.example .env
pip install -r requirements.txt
python scripts/create_admin.py
npm --prefix frontend install
docker compose up --build
```

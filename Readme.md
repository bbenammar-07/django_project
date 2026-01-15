# 🗳️ Django Polls Project

Ce projet est une application **Django** simple basée sur le tutoriel officiel *Polls*, conteneurisée avec **Docker**. Elle permet aux utilisateurs de voter sur des questions et d’afficher les résultats.

---

## 📌 Fonctionnalités

* Affichage des questions disponibles
* Vote sur une question
* Affichage des résultats
* Interface d’administration Django
* Gestion des logs par module
* Déploiement avec Docker

---

## 🏗️ Architecture du projet (MVT)

Django utilise le pattern **MVT (Model – View – Template)** :

### 1️⃣ Model

Les **Models** représentent la base de données.

📂 `polls/models.py`

* `Question`
* `Choice`

Ils définissent la structure des tables et la logique métier liée aux données.

---

### 2️⃣ View

Les **Views** contiennent la logique applicative.

📂 `polls/views.py`

* `IndexView`
* `DetailView`
* `ResultsView`
* `vote`

Elles récupèrent les données depuis les models et les transmettent aux templates.

---

### 3️⃣ Template

Les **Templates** définissent l’interface utilisateur (HTML).

📂 `polls/templates/polls/`

* `index.html`
* `detail.html`
* `results.html`

Ils affichent les données envoyées par les views.

---

### 🔁 Flux MVT

```
Utilisateur → URL → View → Model → View → Template → Utilisateur
```

---

## 📁 Structure du projet

```
mysite/
│
├── mysite/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│
├── polls/
│   ├── migrations/
│   ├── templates/polls/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── logs/
│   ├── polls.views.log
│   └── admin.views.log
│
├── db.sqlite3
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── manage.py
```

---

## 🐳 Lancer le projet avec Docker

### 1️⃣ Prérequis

* Docker
* Docker Compose

Vérification :

```bash
docker --version
docker compose version
```

---

### 2️⃣ Construire l’image Docker

```bash
docker compose build
```

ou

```bash
docker build -t mysite-web .
```

---

### 3️⃣ Lancer l’application

```bash
docker compose up
```

L’application sera disponible sur :
👉 [http://localhost:8000](http://localhost:8000)

---

### 4️⃣ Appliquer les migrations

```bash
docker compose run web python manage.py migrate
```

---

### 5️⃣ Créer un superutilisateur

```bash
docker compose run web python manage.py createsuperuser
```

Accès admin :
👉 [http://localhost:8000/admin](http://localhost:8000/admin)

---

## 📦 Dépendances

📄 `requirements.txt`

```
Django==5.2.1
```

---

## 📜 Logs

Les logs sont séparés par module :

* `logs/polls.views.log` → logs des views Polls
* `logs/admin.views.log` → logs de l’admin Django

Configuration dans :
📂 `mysite/settings.py`

---

## ✅ Tests

Lancer les tests :

```bash
docker compose run web python manage.py test
```

---

## 👨‍💻 Auteur

Projet réalisé dans le cadre de l’apprentissage de **Django & Docker**.

---

## 🚀 Améliorations possibles

* Utiliser PostgreSQL au lieu de SQLite
* Ajouter une authentification utilisateur
* Déployer sur un serveur (Docker + Nginx)
* Ajouter CI/CD

---

✨ *Projet simple, clair et prêt pour évoluer* ✨

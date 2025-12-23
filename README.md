# FastIA – API REST & Modèle IA

## 1. Présentation du projet
Ce projet vise à structurer un jeu de données CSV dans une base de données relationnelle,
à exposer ces données via une API REST (FastAPI), puis à entraîner un modèle de réseau
de neurones à partir des données stockées.

---

## 2. Structure du projet

FastIA_ProClients_Train/
├── app/
│   ├── main.py              # Point d’entrée FastAPI
│   ├── database.py          # Connexion base de données (SQLAlchemy)
│   ├── models.py            # Modèles ORM
│   ├── schemas.py           # Schémas Pydantic (Swagger)
│   ├── crud.py              # Logique CRUD
│   ├── routers/
│   │   ├── clients.py       # Routes clients
│   │   └── train.py         # Route POST /train
│   └── ml/
│       ├── preprocessing.py # Nettoyage et transformation des données
│       └── training.py      # Entraînement du modèle IA
│
├── scripts/
│   ├── create_db.py         # Création base + import CSV
│   └── train_model.py       # Entraînement IA (script)
│
├── data/
│   └── data.csv
│
├── artifacts/
│   ├── loss_curve.png
│   ├── model.pt
│   ├── preprocessing.json
│   └── metrics.json
│
├── requirements.txt
└── README.md

---

## 3. Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## 4. Création de la base de données

```bash
python -m scripts.create_db
```

Ce script :
- crée la base SQLite `fastia.db`
- nettoie les colonnes nécessaires
- insère les données du fichier CSV

---

## 5. Lancement de l’API

```bash
uvicorn app.main:app --reload
```

Swagger :
http://127.0.0.1:8000/docs

---

## 6. Routes API

### Clients
- GET /clients
- GET /clients/{id}
- POST /clients
- DELETE /clients/{id}

### IA
- POST /train

---

## 7. Entraînement du modèle IA

```bash
curl -X POST http://127.0.0.1:8000/train
```

Les livrables générés :
- courbe de loss (train / validation)
- métriques de performance
- modèle entraîné

---

## 8. Conclusion

Le projet met en œuvre une chaîne complète de traitement :
CSV → Base relationnelle → API REST → Modèle IA.
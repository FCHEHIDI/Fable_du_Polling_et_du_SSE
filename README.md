# 📊 Compteur de visiteurs en temps réel
## Polling vs Server-Sent Events (SSE)

![Fable du Polling et du SSE](assets/fable_du_polling_et_du_sse.png)


## 🎯 Objectif

Implémenter et comparer deux approches pour afficher un compteur en temps réel :
- **Polling** : Le client interroge le serveur à intervalles réguliers
- **SSE (Server-Sent Events)** : Le serveur pousse les mises à jour au client

## 🚀 Démarrage rapide

### Installation

```bash
# Installer pipenv si nécessaire
pip install pipenv

# Installer les dépendances
pipenv install

# Lancer le serveur
pipenv run python main.py
```

### Utilisation

1. Ouvrir `index.html` dans un navigateur
2. Choisir un mode (Polling ou SSE)
3. Observer les métriques réseau pendant 60 secondes

## 📁 Structure du projet

```
.
├── main.py                      # Serveur Flask avec endpoints Polling et SSE
├── index.html                   # Client HTML avec interface de test
├── analyse-polling-vs-sse.md    # Analyse comparative détaillée
├── Pipfile                      # Dépendances Python (pipenv)
└── assets/                      # Screenshots et images
    ├── polling.png
    ├── sse.png
    └── fable_du_polling_et_du_sse.png
```

## 🔧 Stack technique

- **Backend** : Python 3.11 + Flask + Flask-CORS
- **Frontend** : HTML5 + JavaScript (EventSource API)
- **Environnement** : pipenv

## 📈 Endpoints disponibles

| Endpoint | Méthode | Description |
|----------|---------|-------------|
| `/api/count` | GET | Retourne le compteur actuel (Polling) |
| `/api/stream` | GET | Stream SSE du compteur (événements temps réel) |

## 💡 Simulation réaliste

Le compteur simule un trafic de visiteurs crédible :
- Nombre initial : 10-50 visiteurs
- Changement toutes les 2-3 secondes
- 70% de probabilité de changement (-3 à +5 visiteurs)
- 30% de probabilité de stagnation
- Contraintes : min=0, max=200

**Pourquoi cette simulation ?**  
Elle permet de mettre en évidence l'inefficacité du Polling : 30% du temps, il interroge le serveur pour rien, alors que SSE ne transmet rien quand il n'y a pas de changement.

## 📊 Résultats attendus

Après 60 secondes d'observation :

| Métrique | Polling | SSE | Économie |
|----------|---------|-----|----------|
| Requêtes HTTP | ~30 | 1 | **-97%** |
| Headers envoyés | ~18 Ko | ~0.6 Ko | **-97%** |
| Connexions TCP | 30 | 1 | **-97%** |

👉 Voir [analyse-polling-vs-sse.md](analyse-polling-vs-sse.md) pour l'analyse complète

## 🎓 Concepts illustrés

### Polling (Pull)
- Client tire les données à intervalles fixes
- Nouvelle connexion HTTP à chaque requête
- Simple mais inefficace (overhead réseau)
- Latence maximum = intervalle de polling

### SSE (Push)
- Serveur pousse les données au client
- Connexion HTTP persistante (keep-alive)
- Efficace : données envoyées uniquement si changement
- Latence minimale (temps réel)

## 🔗 Ressources

- [MDN - Server-Sent Events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Flask Streaming](https://flask.palletsprojects.com/en/2.3.x/patterns/streaming/)
- [EventSource API](https://developer.mozilla.org/en-US/docs/Web/API/EventSource)

---

**Exercice réalisé dans le cadre du cours sur les protocoles temps réel HTTP** 🎓

# Analyse comparative : Polling vs SSE

## 📊 Mesures réseau sur 60 secondes

### Mode Polling (requêtes répétées)

![Polling](assets/polling.png)

**Observations :**
- 30 requêtes HTTP en 60 secondes (1 requête toutes les 2s)
- ~17-18 Ko de headers envoyés
- Chaque requête = nouvelle connexion TCP (handshake complet)
- Le serveur est interrogé même quand le compteur n'a pas changé

---

### Mode SSE (Server-Sent Events)

![SSE](assets/sse.png)

**Observations :**
- 1 seule requête HTTP initiale
- ~0.6 Ko de headers
- Connexion persistante maintenue (keep-alive)
- Le serveur n'envoie des events que lors de changements réels

---

## 🎯 Analyse et conclusion

Le mode **Polling** génère **30 requêtes HTTP** en 1 minute avec environ **18 Ko de headers**, alors que **SSE** n'établit qu'**une seule connexion persistante** avec seulement **0.6 Ko de headers**. La différence est massive : **SSE réduit de 97% le trafic réseau**. 

De plus, SSE n'envoie des données que lors de **changements réels du compteur** (70% du temps selon la simulation), alors que Polling interroge le serveur **systématiquement toutes les 2 secondes**, même quand rien n'a changé. Cette observation confirme l'inefficacité du Polling pour les applications temps réel et démontre la supériorité du modèle push (SSE) sur le modèle pull (Polling).

---

## 📈 Tableau comparatif

| Métrique | Polling | SSE | Économie |
|----------|---------|-----|----------|
| **Requêtes HTTP** | ~30 | 1 | **-97%** |
| **Headers envoyés** | ~18 Ko | ~0.6 Ko | **-97%** |
| **Connexions TCP** | 30 | 1 | **-97%** |
| **Events envoyés** | 30 (systématique) | ~21 (si changement) | **-30%** |
| **Latence max** | 2 secondes | Instantané | - |

---

## 🔧 Stack technique

- **Langage** : Python 3.11
- **Framework** : Flask
- **Dépendances** : flask, flask-cors
- **Gestionnaire d'environnement** : pipenv
- **Client** : HTML/JavaScript (EventSource API)



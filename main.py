
from flask import Flask, jsonify, Response
from flask_cors import CORS
import time
import json
from datetime import datetime
import random
import threading

app = Flask(__name__)
CORS(app)

# ========================================
# Simulation du compteur de visiteurs
# ========================================
class CounterSimulator:
    """Simule un compteur de visiteurs réaliste"""
    
    def __init__(self):
        self.count = random.randint(10, 50)  # Nombre initial aléatoire
        self.lock = threading.Lock()
        self.last_count = self.count
        self._start_simulation()
    
    def _start_simulation(self):
        """Démarre la simulation en arrière-plan"""
        def simulate():
            while True:
                time.sleep(random.uniform(2, 3))  # Toutes les 2-3 secondes
                
                with self.lock:
                    # 70% de chance de changement
                    if random.random() < 0.7:
                        change = random.randint(-3, 5)
                        self.count = max(0, min(200, self.count + change))
        
        thread = threading.Thread(target=simulate, daemon=True)
        thread.start()
    
    def get_count(self):
        """Retourne le compteur actuel"""
        with self.lock:
            return self.count
    
    def has_changed(self):
        """Vérifie si le compteur a changé depuis le dernier appel"""
        with self.lock:
            current = self.count
            changed = current != self.last_count
            self.last_count = current
            return changed, current

# Instance globale du simulateur
counter = CounterSimulator()

# ========================================
# ENDPOINT POLLING : GET /api/count
# ========================================
@app.route('/api/count', methods=['GET'])
def get_count():
    """Endpoint polling : retourne le compteur actuel"""
    
    count = counter.get_count()
    
    return jsonify({
        'count': count,
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    })

# ========================================
# ENDPOINT SSE : GET /api/stream
# ========================================
@app.route('/api/stream', methods=['GET'])
def stream():
    """Endpoint SSE : stream le compteur en temps réel"""

    def generate():
        """Générateur d'événements SSE"""
        # Envoie le compteur initial immédiatement
        initial_count = counter.get_count()
        data = json.dumps({
            'count': initial_count,
            'timestamp': datetime.utcnow().isoformat() + 'Z'
        })
        yield f"data: {data}\n\n"
        
        # Boucle de vérification toutes les 2 secondes
        while True:
            time.sleep(2)
            
            # Envoie SEULEMENT si le compteur a changé
            changed, count = counter.has_changed()
            if changed:
                data = json.dumps({
                    'count': count,
                    'timestamp': datetime.utcnow().isoformat() + 'Z'
                })
                yield f"data: {data}\n\n"

    return Response(
        generate(),
        mimetype='text/event-stream',
        headers={
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive'
        }
    )

if __name__ == '__main__':
    print("🚀 Serveur démarré sur http://localhost:8080")
    print("📊 Compteur de visiteurs en temps réel")
    print("   - Polling: GET http://localhost:8080/api/count")
    print("   - SSE: GET http://localhost:8080/api/stream")
    app.run(
        host='0.0.0.0',
        port=8080,
        debug=True,
        threaded=True
    )
    

    

from flask import Flask, jsonify
from src.storage import load_data

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Bem-vindo à API do Hydrate+",
        "status": "Operante"
    })

@app.route('/api/status', methods=['GET'])
def get_status():
    try:
        data = load_data()
        return jsonify({
            "success": True,
            "data": {
                "consumido_ml": data["consumed"],
                "meta_ml": data["goal"],
                "progresso_porcentagem": (data["consumed"] / data["goal"] * 100) if data["goal"] > 0 else 0
            }
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500
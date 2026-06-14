from flask import Flask, jsonify, render_template_string
from src.storage import load_data

# Importa as funções reais de clima do seu weather.py e monta o dicionário que o HTML espera
try:
    from src.weather import get_current_temperature, hydration_tip_by_weather
    
    def obter_dados_clima():
        try:
            temp = get_current_temperature()
            recomendacao = hydration_tip_by_weather(temp)
            condicao = "Quente" if temp >= 30 else "Agradável"
            return {
                "temperatura": temp,
                "condicao": condicao,
                "recomendacao": recomendacao
            }
        except Exception:
            # Fallback caso a API externa do Open-Meteo falhe ou dê timeout
            return {"temperatura": 25, "condicao": "Agradável", "recomendacao": "Mantenha sua hidratação normal."}
except ImportError:
    def obter_dados_clima():
        return {"temperatura": 25, "condicao": "Agradável", "recomendacao": "Mantenha sua hidratação normal."}

app = Flask(__name__)

# Template HTML/CSS moderno e responsivo para o deploy
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hydrate+ | Monitor de Hidratação</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #e0f2fe 0%, #bae6fd 100%);
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            color: #1e293b;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
            max-width: 450px;
            width: 90%;
            text-align: center;
        }
        h1 {
            color: #0284c7;
            margin-top: 0;
            font-size: 28px;
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 10px;
        }
        .status-badge {
            background-color: #dcfce7;
            color: #15803d;
            padding: 4px 12px;
            border-radius: 50px;
            font-weight: bold;
            font-size: 13px;
            display: inline-block;
            margin-bottom: 25px;
        }
        .info-card {
            background: #f0f9ff;
            border: 1px solid #e0f2fe;
            padding: 18px;
            border-radius: 14px;
            margin-bottom: 15px;
            text-align: left;
        }
        .info-card h3 {
            margin: 0 0 6px 0;
            color: #0369a1;
            font-size: 15px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .info-card p {
            margin: 0;
            font-size: 18px;
            font-weight: 500;
        }
        .clima-box {
            background: #fffbeb;
            border: 1px solid #fef3c7;
            color: #92400e;
        }
        .clima-box h3 {
            color: #b45309;
        }
        .footer {
            margin-top: 25px;
            font-size: 12px;
            color: #64748b;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Hydrate+ 💧</h1>
        <span class="status-badge">● API Integrada ao Supabase</span>
        
        <div class="info-card">
            <h3>Consumo do Dia</h3>
            <p><strong>{{ consumido }} ml</strong> de {{ meta }} ml</p>
            <p style="font-size: 13px; color: #64748b; margin-top: 6px; font-weight: normal;">
                Progresso Geral: <strong>{{ progresso }}%</strong>
            </p>
        </div>

        <div class="info-card clima-box">
            <h3>Condição Climática Real-Time</h3>
            <p>Temperatura: <strong>{{ temperatura }}°C</strong> ({{ condicao }})</p>
            <p style="font-size: 14px; margin-top: 10px; font-weight: 400; line-height: 1.5;">
                ℹ️ {{ recomendacao }}
            </p>
        </div>

        <div class="footer">
            <p>Hydrate+ CLI Ecosystem &copy; 2026</p>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    try:
        # Busca os dados atuais salvos no Banco de Dados
        data = load_data()
        consumido = data.get("consumed", 0)
        meta = data.get("goal", 0)
        progresso = round((consumido / meta * 100), 1) if meta > 0 else 0

        # Busca os dados climáticos reais da API de tempo externa
        dados_clima = obter_dados_clima()
        temp = dados_clima.get("temperatura", "N/A")
        condicao = dados_clima.get("condicao", "Desconhecida")
        recomendacao = dados_clima.get("recomendacao", "Lembre-se de beber água regularmente.")

        # Renderiza a página bonitinha de volta no link principal do deploy
        return render_template_string(
            HTML_TEMPLATE, 
            consumido=consumido, 
            meta=meta, 
            progresso=progresso,
            temperatura=temp,
            condicao=condicao,
            recomendacao=recomendacao
        )
    except Exception as e:
        return f"<h1>Hydrate+</h1><p>Erro na renderização do painel: {str(e)}</p>", 500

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
from flask import Flask, jsonify
from flask_cors import CORS

# Importar servicios
from services.jira_service import obtener_solicitudes
from services.metrics_service import (
    calcular_tiempo_promedio,
    calcular_ratio_aceptacion,
    calcular_gasto_por_categoria
)

# Importar config (solo para campos)
from config_local import FIELD_MONTO, FIELD_CATEGORIA

app = Flask(__name__)
CORS (app)

@app.route("/")
def home():
    return {"mensaje": "API Jira funcionando 🚀"}

@app.route("/metrics")
def metrics():

    # 1. Obtener datos de Jira
    issues = obtener_solicitudes()
    print ("Debug Isuees" , len (issues))

    # 2. Calcular métricas
    tiempo = calcular_tiempo_promedio(issues)
    ratio = calcular_ratio_aceptacion(issues)
    gastos = calcular_gasto_por_categoria(issues, FIELD_MONTO, FIELD_CATEGORIA)

    # 3. Regresar JSON
    return jsonify({
        "tiempo": tiempo,
        "ratio": ratio,
        "gastos": gastos
    })

if __name__ == "__main__":
    app.run(debug=True)
    print("🔥 ARRANCANDO APP...")
from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

@app.route("/")
def hello():
    try:
        db = mysql.connector.connect(
            host="db",          
            user="root",
            password="root",
            database="ejemplo_db"
        )
        return "Flask conectada correctamente a MySQL con Docker Compose"
    except Exception as e:
        return f"Error de conexión a la BD: {e}"

# Nueva ruta POST /api
@app.route("/api", methods=["POST"])
def api():
    try:
        data = request.get_json()  # obtenemos JSON enviado por el cliente
        if not data:
            return jsonify({"error": "No se recibió JSON"}), 400

        # Aquí podrías guardar data en la base de datos si quieres
        return jsonify({"recibido": data}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
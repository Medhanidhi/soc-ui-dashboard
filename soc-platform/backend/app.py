
from flask import Flask, request, jsonify

app = Flask(__name__)

alerts = []

@app.route('/health')
def health():
    return {"status": "SOC API running"}

@app.route('/api/alerts/ingest', methods=['POST'])
def ingest():
    data = request.json
    alerts.append(data)
    return {"message": "alert received", "count": len(alerts)}

@app.route('/api/alerts')
def get_alerts():
    return jsonify(alerts)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "Employee Management API",
        "version": "1.0",
        "status": "running"
    })

@app.route("/api/health")
def health():
    return jsonify({
        "status": "UP",
        "application": "employee-management",
        "environment": "AWS-DEVOPS-LAB"
    }), 200

@app.route("/api/employees")
def employees():
    return jsonify([
        {"id": 1, "name": "Rahul", "department": "IT"},
        {"id": 2, "name": "Amit", "department": "Security"}
    ])

@app.route("/healthz")
def healthz():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

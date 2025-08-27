from flask import Flask, request, jsonify
import subprocess

app = Flask(__name__)

@app.route("/run", methods=["POST"])
def run_script():
    data = request.json
    mode = data.get("mode")
    if not mode:
        return jsonify({"error": "mode is required"}), 400

    cmd = ["python3", "sg_ca.py", "--mode", mode]
    result = subprocess.run(cmd, capture_output=True, text=True)

    return jsonify({
        "stdout": result.stdout,
        "stderr": result.stderr,
        "returncode": result.returncode
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

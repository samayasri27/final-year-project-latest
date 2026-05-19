from flask import Flask, render_template, Response
import subprocess
import os
import sys

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('nexus_ui.html')

@app.route('/run_product')
def run_product():
    def generate():
        process = subprocess.Popen(
            ['python3', 'ai-backend/scratch/integration_tests/master_demo_flow.py'],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1,
            env={**os.environ, "PYTHONPATH": os.path.join(os.getcwd(), "ai-backend/internal")}
        )
        for line in process.stdout:
            yield f"data: {line}\n\n"
        process.wait()
    return Response(generate(), mimetype='text/event-stream')

@app.route('/run_marketing')
def run_marketing():
    def generate():
        process = subprocess.Popen(
            ['python3', 'ai-backend/scratch/integration_tests/marketing_mission.py'],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1,
            env={**os.environ, "PYTHONPATH": os.path.join(os.getcwd(), "ai-backend/internal")}
        )
        # Send default input immediately to bypass the 'Enter Topic' prompt
        process.stdin.write("\n")
        process.stdin.flush()
        
        for line in process.stdout:
            yield f"data: {line}\n\n"
        process.wait()
    return Response(generate(), mimetype='text/event-stream')

if __name__ == '__main__':
    # Using 5002 to avoid potential conflicts
    app.run(port=5002, debug=True)

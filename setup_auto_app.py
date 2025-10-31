import os

project_name = "auto_app"
os.makedirs(project_name, exist_ok=True)

# app.py
app_code = '''from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "🚀 Auto App is Live!"

@app.route('/status')
def status():
    return jsonify({
        "status": "running",
        "message": "Your Render app is working perfectly"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
'''
with open(f"{project_name}/app.py", "w", encoding="utf-8") as f:
    f.write(app_code)

# requirements.txt
with open(f"{project_name}/requirements.txt", "w", encoding="utf-8") as f:
    f.write("Flask==2.3.3\ngunicorn\n")

# Procfile
with open(f"{project_name}/Procfile", "w", encoding="utf-8") as f:
    f.write("web: gunicorn app:app\n")

# .gitignore
with open(f"{project_name}/.gitignore", "w", encoding="utf-8") as f:
    f.write("__pycache__/\n*.pyc\n.env\n")

# Git init
os.system(f"cd {project_name} && git init")
print(f"✅ Project '{project_name}' created and ready for GitHub + Render deployment.")
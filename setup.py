import os
import json

# Folder Structure
folders = [
    "LearnEd",
    "LearnEd/templates",
    "LearnEd/static/notes",
    "LearnEd/static/projects"
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# data.json
data = {
    "notes": [
        {"title": "JEE Physics Notes", "link": "static/notes/physics.pdf"},
        {"title": "Math Sample Paper", "link": "static/notes/math.pdf"}
    ],
    "quizzes": [
        {"question": "2+2=?", "options": ["3","4","5"], "answer": "4"}
    ],
    "projects": [
        {"title": "Science Project", "description": "Solar System Model", "link": "static/projects/solar_model.pdf"}
    ]
}

with open("LearnEd/data.json", "w") as f:
    json.dump(data, f, indent=4)

# app.py
app_code = '''from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

with open('data.json', 'r') as f:
    data = json.load(f)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/notes', methods=['GET'])
def get_notes():
    return jsonify(data['notes'])

@app.route('/api/notes', methods=['POST'])
def add_note():
    new_note = request.json
    data['notes'].append(new_note)
    with open('data.json', 'w') as f:
        json.dump(data, f, indent=4)
    return jsonify(new_note), 201

@app.route('/api/quizzes', methods=['GET'])
def get_quizzes():
    return jsonify(data['quizzes'])

@app.route('/api/projects', methods=['GET'])
def get_projects():
    return jsonify(data['projects'])

if __name__ == '__main__':
    app.run(debug=True)
'''

with open("LearnEd/app.py", "w") as f:
    f.write(app_code)

# index.html
html_code = '''<!DOCTYPE html>
<html>
<head>
  <title>LearnEd</title>
</head>
<body>
  <h1>Notes</h1>
  <div id="notes"></div>

  <h1>Quizzes</h1>
  <div id="quizzes"></div>

  <h1>Projects</h1>
  <div id="projects"></div>

  <script>
    fetch('/api/notes')
      .then(res => res.json())
      .then(notes => {
        let div = document.getElementById('notes');
        notes.forEach(n => {
          let d = document.createElement('div');
          d.innerHTML = `<a href="${n.link}">${n.title}</a>`;
          div.appendChild(d);
        });
      });

    fetch('/api/quizzes')
      .then(res => res.json())
      .then(qs => {
        let div = document.getElementById('quizzes');
        qs.forEach(q => {
          let d = document.createElement('div');
          d.innerHTML = `${q.question} - Options: ${q.options.join(', ')}`;
          div.appendChild(d);
        });
      });

    fetch('/api/projects')
      .then(res => res.json())
      .then(ps => {
        let div = document.getElementById('projects');
        ps.forEach(p => {
          let d = document.createElement('div');
          d.innerHTML = `<b>${p.title}</b> - ${p.description} (<a href="${p.link}">View</a>)`;
          div.appendChild(d);
        });
      });
  </script>
</body>
</html>
'''

with open("LearnEd/templates/index.html", "w") as f:
    f.write(html_code)

print("✅ LearnEd structure created successfully! Navigate to 'LearnEd' folder and run 'python app.py'")

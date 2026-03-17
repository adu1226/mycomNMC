from flask import Flask, request, render_template, jsonify
import json
import os

app = Flask(__name__)

# Store complaints in a simple JSON file (for demo; use a database in production)
COMPLAINTS_FILE = 'complaints.json'

def load_complaints():
    if os.path.exists(COMPLAINTS_FILE):
        with open(COMPLAINTS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_complaints(complaints):
    with open(COMPLAINTS_FILE, 'w') as f:
        json.dump(complaints, f, indent=4)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/submit_complaint', methods=['POST'])
def submit_complaint():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    complaint = data.get('complaint')
    
    if not name or not email or not complaint:
        return jsonify({'success': False, 'message': 'All fields are required'}), 400
    
    complaints = load_complaints()
    new_complaint = {
        'id': len(complaints) + 1,
        'name': name,
        'email': email,
        'complaint': complaint,
        'status': 'Pending'
    }
    complaints.append(new_complaint)
    save_complaints(complaints)
    
    return jsonify({'success': True, 'message': 'Complaint submitted successfully!'})

@app.route('/admin')
def admin():
    complaints = load_complaints()
    return render_template('admin.html', complaints=complaints)

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, request, jsonify, g, send_from_directory
from flask_cors import CORS
import sqlite3
import os
import uuid
from werkzeug.utils import secure_filename
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests

# Configuration
DATABASE = 'unicare.db'
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf', 'doc', 'docx'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB file limit

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def get_db():
    """Get database connection with row factory for dict-like access."""
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    """Close database connection after request."""
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    """Initialize database tables."""
    with app.app_context():
        db = get_db()
        # Users table
        db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                gs_record_id TEXT PRIMARY KEY,
                id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                security_q1 TEXT,
                security_q2 TEXT,
                security_q3 TEXT
            )
        ''')
        # Complaints table
        db.execute('''
            CREATE TABLE IF NOT EXISTS complaints (
                gs_record_id TEXT PRIMARY KEY,
                id TEXT NOT NULL,
                user_id TEXT NOT NULL,
                student_name TEXT NOT NULL,
                category TEXT NOT NULL,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL,
                date_created TEXT NOT NULL,
                admin_response TEXT,
                rejection_reason TEXT,
                file_name TEXT
            )
        ''')
        db.commit()

init_db()

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Serve HTML files from templates/ folder
@app.route('/')
def index():
    """Serve the main index.html page."""
    try:
        return send_from_directory('templates', 'index.html')
    except FileNotFoundError:
        return jsonify({'error': 'index.html not found'}), 404

@app.route('/<path:filename>')
def serve_html(filename):
    """Serve other HTML files from templates/ folder."""
    if filename.endswith('.html'):
        try:
            return send_from_directory('templates', filename)
        except FileNotFoundError:
            return jsonify({'error': f'{filename} not found'}), 404
    # For other static files (if any), serve from root
    try:
        return send_from_directory('.', filename)
    except FileNotFoundError:
        return jsonify({'error': f'{filename} not found'}), 404

# Users Routes (unchanged)
@app.route('/tables/users', methods=['GET'])
def get_users():
    """Get all users with optional limit."""
    try:
        db = get_db()
        limit = request.args.get('limit', 1000, type=int)
        users = db.execute('SELECT * FROM users LIMIT ?', (limit,)).fetchall()
        return jsonify({'data': [dict(user) for user in users]})
    except Exception as e:
        app.logger.error(f'Error fetching users: {e}')
        return jsonify({'error': 'Failed to fetch users'}), 500

@app.route('/tables/users/<user_id>', methods=['GET'])
def get_user(user_id):
    """Get a specific user by ID."""
    try:
        db = get_db()
        user = db.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
        if user is None:
            return jsonify({'error': 'User not found'}), 404
        return jsonify(dict(user))
    except Exception as e:
        app.logger.error(f'Error fetching user {user_id}: {e}')
        return jsonify({'error': 'Failed to fetch user'}), 500

@app.route('/tables/users', methods=['POST'])
def create_user():
    """Create a new user."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON data'}), 400
        
        gs_record_id = str(uuid.uuid4())
        db = get_db()
        db.execute('''
            INSERT INTO users (gs_record_id, id, name, email, password, role, security_q1, security_q2, security_q3)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (gs_record_id, data['id'], data['name'], data['email'], data['password'], data['role'],
              data.get('security_q1'), data.get('security_q2'), data.get('security_q3')))
        db.commit()
        return jsonify(data), 201
    except sqlite3.IntegrityError:
        return jsonify({'error': 'User ID already exists'}), 409
    except Exception as e:
        app.logger.error(f'Error creating user: {e}')
        return jsonify({'error': 'Failed to create user'}), 500

@app.route('/tables/users/<record_id>', methods=['PUT'])
def update_user(record_id):
    """Update an existing user."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON data'}), 400
        
        db = get_db()
        db.execute('''
            UPDATE users SET name = ?, email = ?, password = ?, role = ?, security_q1 = ?, security_q2 = ?, security_q3 = ?
            WHERE gs_record_id = ?
        ''', (data.get('name'), data.get('email'), data.get('password'), data.get('role'),
              data.get('security_q1'), data.get('security_q2'), data.get('security_q3'), record_id))
        db.commit()
        
        user = db.execute('SELECT * FROM users WHERE gs_record_id = ?', (record_id,)).fetchone()
        if user is None:
            return jsonify({'error': 'User not found'}), 404
        return jsonify(dict(user))
    except Exception as e:
        app.logger.error(f'Error updating user {record_id}: {e}')
        return jsonify({'error': 'Failed to update user'}), 500

# Complaints Routes (unchanged)
@app.route('/tables/complaints', methods=['GET'])
def get_complaints():
    """Get all complaints with optional limit and sorting."""
    try:
        db = get_db()
        limit = request.args.get('limit', 1000, type=int)
        sort = request.args.get('sort', '')
        query = 'SELECT * FROM complaints'
        if sort == '-date_created':
            query += ' ORDER BY date_created DESC'
        query += ' LIMIT ?'
        complaints = db.execute(query, (limit,)).fetchall()
        return jsonify({'data': [dict(complaint) for complaint in complaints]})
    except Exception as e:
        app.logger.error(f'Error fetching complaints: {e}')
        return jsonify({'error': 'Failed to fetch complaints'}), 500

@app.route('/tables/complaints/<complaint_id>', methods=['GET'])
def get_complaint(complaint_id):
    """Get a specific complaint by ID."""
    try:
        db = get_db()
        complaint = db.execute('SELECT * FROM complaints WHERE gs_record_id = ?', (complaint_id,)).fetchone()
        if complaint is None:
            return jsonify({'error': 'Complaint not found'}), 404
        return jsonify(dict(complaint))
    except Exception as e:
        app.logger.error(f'Error fetching complaint {complaint_id}: {e}')
        return jsonify({'error': 'Failed to fetch complaint'}), 500

@app.route('/tables/complaints', methods=['POST'])
def create_complaint():
    """Create a new complaint with optional file upload."""
    try:
        file_name = ''
        if request.is_json:
            data = request.get_json()
            file_name = data.get('file_name', '')
        else:
            data = request.form.to_dict()
            if 'file' in request.files:
                file = request.files['file']
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    unique_filename = f"{uuid.uuid4().hex}_{filename}"
                    file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_filename))
                    file_name = unique_filename
        
        gs_record_id = str(uuid.uuid4())
        date_created = datetime.utcnow().isoformat()
        
        db = get_db()
        db.execute('''
            INSERT INTO complaints (gs_record_id, id, user_id, student_name, category, title, description, priority, status, date_created, admin_response, rejection_reason, file_name)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (gs_record_id, data['id'], data['user_id'], data['student_name'], data['category'], data['title'],
              data['description'], data['priority'], data['status'], date_created, data.get('admin_response', ''),
              data.get('rejection_reason', ''), file_name))
        db.commit()
        
        complaint = db.execute('SELECT * FROM complaints WHERE gs_record_id = ?', (gs_record_id,)).fetchone()
        return jsonify(dict(complaint)), 201
    except Exception as e:
        app.logger.error(f'Error creating complaint: {e}')
        return jsonify({'error': 'Failed to create complaint'}), 500

@app.route('/tables/complaints/<record_id>', methods=['PATCH'])
def update_complaint(record_id):
    """Update an existing complaint."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON data'}), 400
        
        db = get_db()
        db.execute('''
            UPDATE complaints SET status = ?, admin_response = ?, rejection_reason = ?
            WHERE gs_record_id = ?
        ''', (data.get('status'), data.get('admin_response'), data.get('rejection_reason'), record_id))
        db.commit()
        
        complaint = db.execute('SELECT * FROM complaints WHERE gs_record_id = ?', (record_id,)).fetchone()
        if complaint is None:
            return jsonify({'error': 'Complaint not found'}), 404
        return jsonify(dict(complaint))
    except Exception as e:
        app.logger.error(f'Error updating complaint {record_id}: {e}')
        return jsonify({'error': 'Failed to update complaint'}), 500

@app.route('/tables/complaints/<record_id>', methods=['DELETE'])
def delete_complaint(record_id):
    """Delete a complaint."""
    try:
        db = get_db()
        db.execute('DELETE FROM complaints WHERE gs_record_id = ?', (record_id,))
        db.commit()
        return '', 204
    except Exception as e:
        app.logger.error(f'Error deleting complaint {record_id}: {e}')
        return jsonify({'error': 'Failed to delete complaint'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
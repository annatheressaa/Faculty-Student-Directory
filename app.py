from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = 'obsidian_secret_key'

def get_db():
    return mysql.connector.connect(
        host="localhost", user="root", password="", database="university_db"
    )

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    user = cursor.fetchone()
    db.close()

    if user:
        session['user'] = user['username']
        return redirect(url_for('dashboard'))
    flash("Invalid Credentials")
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('index'))
    
    search = request.args.get('search', '')
    dept_filter = request.args.get('dept', '')
    
    db = get_db()
    cursor = db.cursor(dictionary=True)
    
    # Get Departments
    cursor.execute("SELECT * FROM departments")
    depts = cursor.fetchall()
    
    # Search and Filter Logic
    query = """
        SELECT s.*, d.dept_name 
        FROM students s 
        LEFT JOIN departments d ON s.dept_id = d.dept_id 
        WHERE (s.full_name LIKE %s OR s.email LIKE %s)
    """
    params = [f"%{search}%", f"%{search}%"]
    
    if dept_filter:
        query += " AND d.dept_name = %s"
        params.append(dept_filter)
    
    query += " ORDER BY s.full_name ASC"
    
    cursor.execute(query, tuple(params))
    students = cursor.fetchall()
    db.close()
    
    return render_template('dashboard.html', students=students, depts=depts)

@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form['name']
    email = request.form['email']
    dept_id = request.form['dept_id']
    
    db = get_db()
    cursor = db.cursor()
    try:
        cursor.execute("INSERT INTO students (full_name, email, dept_id) VALUES (%s, %s, %s)", (name, email, dept_id))
        db.commit()
    except:
        flash("Email already exists!")
    db.close()
    return redirect(url_for('dashboard'))

@app.route('/delete/<int:id>')
def delete_student(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM students WHERE student_id = %s", (id,))
    db.commit()
    db.close()
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
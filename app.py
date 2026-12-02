from flask import Flask, render_template, request, redirect, url_for, jsonify
import mysql.connector

app = Flask(__name__)

# Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ecotrack_db"
    )

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Login Page

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
        user = cursor.fetchone()
        db.close()

        if user:
            # Login successful! Ab email ke sath dashboard bhej dein
            return redirect(url_for('dashboard', user_email=email))
        else:
            return "Ghalat Email ya Password! Wapis jayein."
            
    return render_template('login.html')
# Sign Up Page (Naya Account Banane Ke Liye)
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        db = get_db_connection()
        cursor = db.cursor()
        
        # Check karein ke email pehle se maujood hai ya nahi
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        existing_user = cursor.fetchone()
        
        if existing_user:
            db.close()
            return "<h3 style='text-align:center; color:red;'>Ye email pehle se registered hai! Wapis <a href='/login'>Login</a> karein.</h3>"
            
        # Naya user database mein daalein (shuru mein 0 points ke sath)
        cursor.execute("INSERT INTO users (email, password, points) VALUES (%s, %s, 0)", (email, password))
        db.commit()
        db.close()
        
        return "<h3 style='text-align:center; color:green;'>Account ban gaya! Ab aap <a href='/login'>Login</a> kar sakte hain.</h3>"
        
    return render_template('signup.html')

# Dashboard Page (Email URL se lega)
# Dashboard Page
@app.route('/dashboard')
def dashboard():
    # URL se email nikalna
    current_email = request.args.get('user_email')
    if not current_email:
        return redirect(url_for('login'))

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT points FROM users WHERE email = %s", (current_email,))
    user = cursor.fetchone()
    db.close()
    
    user_points = user['points'] if user and user['points'] is not None else 0
    return render_template('dashboard.html', points=user_points, email=current_email)

# Update Points (Database mein save karega)
@app.route('/update_points', methods=['POST'])
def update_points():
    data = request.get_json()
    new_points = data.get('points')
    email = data.get('email') # JavaScript se email aayega
    
    if not email:
        return jsonify({"status": "error", "message": "Email missing"})

    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("UPDATE users SET points = %s WHERE email = %s", (new_points, email))
    db.commit()
    db.close()
    
    return jsonify({"status": "success"})

# Baaki Pages
@app.route('/profile')
def profile():
    user_email = 'test@gmail.com'  # <--- Ye line andar (right side) honi chahiye
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT points FROM users WHERE email = %s", (user_email,))
    user = cursor.fetchone()
    db.close()
    
    points = user['points'] if user else 0
    return render_template('profile.html', points=points)
    
    

@app.route('/leaderboard')
def leaderboard():
    return render_template('leaderboard.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    application = app
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "replace_this_with_a_secret_key"

# Dummy credentials (for demo)
USERNAME = "admin"
PASSWORD = "12345"

@app.route('/')
def home():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    if username == USERNAME and password == PASSWORD:
        session['user'] = username
        return redirect(url_for('dashboard'))
    else:
        return render_template('index.html', error="Invalid credentials")

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('home'))
    return render_template('dashboard.html', user=session['user'])

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

# --- Service pages ---
@app.route('/service1')
def service1():
    if 'user' not in session:
        return redirect(url_for('home'))
    return render_template('service1.html')

@app.route('/service2')
def service2():
    if 'user' not in session:
        return redirect(url_for('home'))
    return render_template('service2.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


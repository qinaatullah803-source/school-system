from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "secret_key_123" # سیشن محفوظ رکھنے کے لیے

# ڈیٹا بیس کی سیٹنگ (SQLite)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///school.db'
db = SQLAlchemy(app)

# طالب علم کا ڈیٹا بیس ماڈل
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    father_name = db.Column(db.String(100), nullable=False)
    roll_number = db.Column(db.String(50), unique=True, nullable=False)
    student_class = db.Column(db.String(50), nullable=False)
    address = db.Column(db.Text, nullable=False)

# ڈیٹا بیس بنانا
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    if 'logged_in' in session:
        students = Student.query.all()
        return render_template('dashbord.html', students=students)
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == 'admin123': # یہاں اپنا پاس ورڈ رکھیں
            session['logged_in'] = True
            return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/add_student', methods=['POST'])
def add_student():
    if 'logged_in' in session:
        new_student = Student(
            name=request.form['name'],
            father_name=request.form['father_name'],
            roll_number=request.form['roll_number'],
            student_class=request.form['student_class'],
            address=request.form['address']
        )
        db.session.add(new_student)
        db.session.commit()
        return redirect(url_for('index'))
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))
@app.route('/delete/<int:id>')
def delete_student(id):
    if 'logged_in' in session:
        student_to_delete = Student.query.get_or_4_0_4(id)
        db.session.delete(student_to_delete)
        db.session.commit()
        return redirect(url_for('index'))
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
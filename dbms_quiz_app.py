from flask import Flask, render_template_string, request, redirect, session
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = "your_secret_key"

# ---------------- MySQL Configuration ----------------
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'        # your MySQL username
app.config['MYSQL_PASSWORD'] = 'Krutik@77'        # your MySQL password
app.config['MYSQL_DB'] = 'quiz_app'
mysql = MySQL(app)

# ---------------- HTML Template ----------------
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>DBMS Quiz Login</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-900 text-white flex items-center justify-center min-h-screen">
    <div class="bg-slate-800 p-8 rounded-2xl w-96 shadow-lg text-center">
        {% if not session.get('username') %}
            <h2 class="text-2xl font-bold mb-4">Login to DBMS Quiz</h2>

            <form method="POST" action="/login">
                <input type="text" name="username" placeholder="Username" required
                    class="w-full p-2 mb-3 rounded bg-slate-700 border border-slate-600 text-white">
                <input type="password" name="password" placeholder="Password" required
                    class="w-full p-2 mb-3 rounded bg-slate-700 border border-slate-600 text-white">
                <button type="submit" class="w-full bg-blue-600 hover:bg-blue-700 p-2 rounded font-semibold">Login</button>
            </form>

            <p class="mt-4 text-gray-300">Don't have an account?</p>
            <form method="POST" action="/register">
                <input type="text" name="new_username" placeholder="New Username" required
                    class="w-full p-2 mt-3 rounded bg-slate-700 border border-slate-600 text-white">
                <input type="password" name="new_password" placeholder="New Password" required
                    class="w-full p-2 mt-3 rounded bg-slate-700 border border-slate-600 text-white">
                <button type="submit" class="w-full bg-green-600 hover:bg-green-700 mt-3 p-2 rounded font-semibold">Register</button>
            </form>
        {% else %}
            <!-- Quiz Section -->
            <h1 class="text-3xl font-bold text-blue-400 mb-4">Welcome, {{ session.username }} 👋</h1>
            <p class="text-lg text-gray-300 mb-6">Let's start your DBMS Quiz!</p>
            
            <div id="quiz-area" class="text-left bg-slate-700 p-6 rounded-xl"></div>
            
            <form action="/logout" method="POST">
                <button type="submit" class="mt-6 w-full bg-red-600 hover:bg-red-700 p-2 rounded font-semibold">Logout</button>
            </form>

            <script>
                const quizData = [
                    {question: "1. What does DBMS stand for?", options: ["Database Management System", "Data Business Management System", "Database Machine System", "Data Backup Management System"], answer: "Database Management System"},
                    {question: "2. Which of the following is NOT a type of database model?", options: ["Hierarchical", "Relational", "Network", "Linear"], answer: "Linear"},
                    {question: "3. SQL stands for?", options: ["Structured Query Language", "System Query Logic", "Sequential Query Language", "Structured Question Language"], answer: "Structured Query Language"},
                    {question: "4. Which command is used to remove all records from a table?", options: ["DELETE", "DROP", "TRUNCATE", "REMOVE"], answer: "TRUNCATE"},
                    {question: "5. Which key uniquely identifies a record in a table?", options: ["Primary Key", "Foreign Key", "Composite Key", "Candidate Key"], answer: "Primary Key"}
                ];

                let index = 0;
                let score = 0;
                const quizArea = document.getElementById("quiz-area");

                function showQuestion() {
                    if (index >= quizData.length) {
                        quizArea.innerHTML = `<h2 class='text-2xl font-bold text-green-400'>Your Score: ${score}/${quizData.length}</h2>`;
                        return;
                    }

                    const q = quizData[index];
                    quizArea.innerHTML = `
                        <h3 class="text-xl font-semibold mb-4">${q.question}</h3>
                        ${q.options.map(opt => `
                            <button onclick="checkAnswer('${opt}')" 
                                class="block w-full mb-2 p-2 rounded bg-slate-600 hover:bg-slate-500">${opt}</button>
                        `).join('')}
                    `;
                }

                function checkAnswer(opt) {
                    const q = quizData[index];
                    if (opt === q.answer) score++;
                    index++;
                    showQuestion();
                }

                showQuestion();
            </script>
        {% endif %}
    </div>
</body>
</html>
"""

# ---------------- Routes ----------------
@app.route('/')
def home():
    return render_template_string(HTML_PAGE)

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    user = cur.fetchone()
    cur.close()
    if user:
        session['username'] = username
    return redirect('/')

@app.route('/register', methods=['POST'])
def register():
    username = request.form['new_username']
    password = request.form['new_password']
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    mysql.connection.commit()
    cur.close()
    session['username'] = username
    return redirect('/')

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('username', None)
    return redirect('/')

if __name__ == '__main__':
    print("Server running on http://127.0.0.1:5000/")
    app.run(debug=True)

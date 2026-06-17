from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():

    if request.method == 'POST':
        task = request.form.get('task')

        if task:
            tasks.append(task)

    return render_template('dashboard.html', tasks=tasks)

@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

    return redirect('/dashboard')

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary storage (later you can connect with a database)
expenses = []

@app.route('/')
def index():
    total = sum(expense['amount'] for expense in expenses)
    return render_template('index.html', expenses=expenses, total=total)

@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        amount = float(request.form['amount'])
        category = request.form['category']
        note = request.form['note']

        expenses.append({
            'amount': amount,
            'category': category,
            'note': note
        })

        return redirect(url_for('index'))

    return render_template('add_expense.html')

if __name__ == '__main__':
    app.run(debug=True)

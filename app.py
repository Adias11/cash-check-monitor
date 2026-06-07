from flask import Flask, render_template, request, redirect, Response
import sqlite3

app = Flask(__name__)


# Create Database
def create_database():

    conn = sqlite3.connect("cashcheck.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cash_checks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        service_centre TEXT,
        business_date TEXT,
        cash_amount REAL,
        atm_amount REAL,
        status TEXT,
        exception_flag TEXT,
        approval_status TEXT DEFAULT 'Pending'
    )
    """)

    conn.commit()
    conn.close()


# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# Submit Form
@app.route('/submit', methods=['POST'])
def submit():

    service_centre = request.form['service_centre']
    business_date = request.form['business_date']
    cash_amount = request.form['cash_amount']
    atm_amount = request.form['atm_amount']
    status = request.form['status']

    if service_centre == "Harare Main":
        limit = 10000
    elif service_centre == "Borrowdale":
        limit = 8000
    elif service_centre == "Chitungwiza":
        limit = 7000
    else:
        limit = 10000

    if float(cash_amount) > limit:
        exception_flag = "YES"
    else:
        exception_flag = "NO"

    conn = sqlite3.connect("cashcheck.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO cash_checks (
        service_centre,
        business_date,
        cash_amount,
        atm_amount,
        status,
        exception_flag,
        approval_status
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        service_centre,
        business_date,
        cash_amount,
        atm_amount,
        status,
        exception_flag,
        "Pending"
    ))

    conn.commit()
    conn.close()

    return redirect('/dashboard')


# Dashboard
@app.route('/dashboard')
def dashboard():

    search = request.args.get('search', '')

    conn = sqlite3.connect("cashcheck.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM cash_checks")
    total_submissions = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*)
    FROM cash_checks
    WHERE approval_status='Pending'
    """)
    pending_submissions = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*)
    FROM cash_checks
    WHERE approval_status='Approved'
    """)
    approved_count = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*)
    FROM cash_checks
    WHERE approval_status='Rejected'
    """)
    rejected_count = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*)
    FROM cash_checks
    WHERE exception_flag='YES'
    """)
    exception_count = cursor.fetchone()[0]

    if search:
        cursor.execute("""
        SELECT *
        FROM cash_checks
        WHERE service_centre LIKE ?
        """, ('%' + search + '%',))
    else:
        cursor.execute("SELECT * FROM cash_checks")

    records = cursor.fetchall()

    conn.close()

    return render_template(
        'dashboard.html',
        records=records,
        total_submissions=total_submissions,
        pending_submissions=pending_submissions,
        approved_count=approved_count,
        rejected_count=rejected_count,
        exception_count=exception_count,
        search=search
    )


# Manager Screen
@app.route('/manager')
def manager():

    conn = sqlite3.connect("cashcheck.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM cash_checks")
    records = cursor.fetchall()

    conn.close()

    return render_template(
        'manager.html',
        records=records
    )


# Approve
@app.route('/approve/<int:id>')
def approve(id):

    conn = sqlite3.connect("cashcheck.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE cash_checks
    SET approval_status='Approved'
    WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect('/manager')


# Reject
@app.route('/reject/<int:id>')
def reject(id):

    conn = sqlite3.connect("cashcheck.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE cash_checks
    SET approval_status='Rejected'
    WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect('/manager')


# Export CSV
@app.route('/export')
def export():

    conn = sqlite3.connect("cashcheck.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM cash_checks")
    records = cursor.fetchall()

    conn.close()

    csv_data = "ID,Service Centre,Business Date,Cash Amount,ATM Amount,Status,Exception,Approval Status\n"

    for row in records:
        csv_data += f"{row[0]},{row[1]},{row[2]},{row[3]},{row[4]},{row[5]},{row[6]},{row[7]}\n"

    return Response(
        csv_data,
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=cash_check_report.csv"
        }
    )


if __name__ == '__main__':
    create_database()
    app.run(debug=True)
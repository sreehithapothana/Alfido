from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample Doctors Data
doctors = [
    {
        "id": 1,
        "name": "Dr. Sharma",
        "specialization": "Cardiologist"
    },
    {
        "id": 2,
        "name": "Dr. Reddy",
        "specialization": "Dermatologist"
    },
    {
        "id": 3,
        "name": "Dr. Khan",
        "specialization": "Neurologist"
    }
]

# Store Appointments
appointments = []


# Home Page
@app.route('/')
def home():
    return render_template('home.html')


# Doctors Page
@app.route('/doctors')
def doctors_page():
    return render_template(
        'doctors.html',
        doctors=doctors
    )


# Book Appointment
@app.route('/book/<int:doctor_id>', methods=['GET', 'POST'])
def book_appointment(doctor_id):

    doctor = next(
        (d for d in doctors if d["id"] == doctor_id),
        None
    )

    if doctor is None:
        return "Doctor Not Found"

    if request.method == 'POST':

        patient_name = request.form.get('patient_name')
        date = request.form.get('date')

        appointments.append({
            "patient": patient_name,
            "doctor": doctor["name"],
            "date": date
        })

        return redirect(url_for('view_appointments'))

    return render_template(
        'book.html',
        doctor=doctor
    )


# View Appointments
@app.route('/appointments')
def view_appointments():
    return render_template(
        'appointments.html',
        appointments=appointments
    )


# Cancel Appointment
@app.route('/cancel/<int:index>')
def cancel(index):

    if 0 <= index < len(appointments):
        appointments.pop(index)

    return redirect(url_for('view_appointments'))


# Test Route
@app.route('/test')
def test():
    return "Flask is Working Successfully!"


# Run Application
if __name__ == '__main__':
    app.run(debug=True)
import socket
from flask import Flask, request, render_template, url_for, redirect
import qrcode
import os
from database import get_db_connection,initialize_database

app = Flask(__name__)
qrdata=""
def generate_key_value_qrcode(key, value, filename="static/qrcode.png"):
    base_url = f"http://{hosts}:5000/profile"
    data = f"{base_url}?{key}={value}"
    global qrdata
    qrdata =data
    qr = qrcode.QRCode(version=2, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('register.html')

@app.route('/check_patient', methods=['POST'])
def check_patient():
    patient_id = request.form['patient_id']
    conn = get_db_connection(1)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM DETAILS WHERE id=?", (patient_id,))
    patient = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if patient:
        generate_key_value_qrcode("patient_id", patient_id)
        return render_template('qr_display.html', patient_id=patient_id,link=qrdata)
    else:
        return render_template('details_form.html', patient_id=patient_id)

@app.route('/register', methods=['POST'])
def register():
    patient_id = request.form['patient_id']
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']
    link=qrdata
    conn = get_db_connection(1)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO DETAILS (id, name, age, gender) VALUES (?, ?, ?, ?)", (patient_id, name, age, gender))
    conn.commit()
    cursor.close()
    conn.close()

    generate_key_value_qrcode("patient_id", patient_id)
    return render_template('qr_display.html', patient_id=patient_id,link=qrdata)

@app.route('/profile')
def profile():
    patient_id = request.args.get('patient_id')

    conn = get_db_connection(1)
    cursor = conn.cursor()
    cursor.execute("SELECT name, age, gender FROM details WHERE id=?", (patient_id,))
    patient = cursor.fetchone()
    cursor.close()
    conn.close()

    
    if patient:
        name, age, gender = patient['name'], patient['age'], patient['gender']
        return render_template('profile.html', patient_id=patient_id, name=name, age=age, gender=gender)
    else:
        return "Patient not found", 404

@app.route('/add_history', methods=['GET'])
def add_history():
    patient_id = request.args.get('patient_id')
    return render_template('add_history.html', patient_id=patient_id)
    #return render_template('hi.html', patient_id=patient_id)

@app.route('/submit_history', methods=['POST'])
def submit_history():
    patient_id = request.form['patient_id']
    return redirect(url_for('profile', patient_id=patient_id))
@app.route('/adder',methods=['POST'])
def adder():
    
    Name = str(request.form['Name'])
    Age = request.form['Age']
    Gender = str(request.form['Gender'])
   # DOB = str(request.form['DOB'])       
    BloodGroup = str(request.form['BloodGroup'])
    Photo = str(request.files['Photo'].read())
    Contact = str(request.form['Contact'])
    EmergencyContact = str(request.form['EmergencyContact'])
    # Address = str(request.form['Address'])
    # MedicalProblems = request.form.get('medicalproblems') == 'yes'
    # Allergy = request.form.get('Allergy') == 'yes'
    # Surgery = request.form.get('Surgery') == 'yes'
    # Pregnancy = request.form.get('Pregnancy') == 'yes'
    conn = get_db_connection(2)
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO Patient (Name, Gender, Age, BloodGroup, Contact, EmergencyContact) VALUES (?, ?, ?, ?, ?, ?) ''', (Name, Gender, Age, BloodGroup, Photo, Contact, EmergencyContact))#, Address, MedicalProblems, Allergy, Surgery, Pregnancy))
    #cursor.execute('INSERT INTO Patient(Name) VALUES (?)',(Namer,))
    conn.commit()
    conn.close()
    return redirect(url_for('profile'))
    

@app.route('/add_record', methods=['GET', 'POST'])
def add_record():
    if request.method == 'POST':
        form_type = request.form['formType']
        
        if form_type == 'pregnancyForm':
            MotherAge = request.form['MotherAge']
            DeliveryType = request.form['DeliveryType']
            Complication = request.form['Complication']
            ChildGender = request.form['ChildGender']
            ChildDOB = request.form['ChildDOB']
            Trimester = request.form['Trimester']
            conn = get_db_connection(2)
            conn.execute('INSERT INTO Pregnancy (MotherAge, DeliveryType, Complication, ChildGender, ChildDOB, Trimester) VALUES (?, ?, ?, ?, ?, ?)',
                         (MotherAge, DeliveryType, Complication, ChildGender, ChildDOB, Trimester))
            conn.commit()
            conn.close()
        
        elif form_type == 'surgeryForm':
            PatientID = request.form['PatientID']
            SurgeryType = request.form['SurgeryType']
            Period = request.form['Period']
            Outcome = request.form['Outcome']
            conn = get_db_connection(2)
            conn.execute('INSERT INTO Surgery (PatientID, SurgeryType, Period, Outcome) VALUES (?, ?, ?, ?)',
                         (PatientID, SurgeryType, Period, Outcome))
            conn.commit()
            conn.close()
        
        elif form_type == 'vaccinationForm':
            PatientID = request.form['PatientID']
            VaccinationName = request.form['VaccinationName']
            DateOfVaccination = request.form['DateOfVaccination']
            Dosage = request.form['Dosage']
            conn = get_db_connection(2)
            conn.execute('INSERT INTO Vaccination (PatientID, VaccinationName, DateOfVaccination, Dosage) VALUES (?, ?, ?, ?)',
                         (PatientID, VaccinationName, DateOfVaccination, Dosage))
            conn.commit()
            conn.close()
        
        elif form_type == 'dailyInputForm':
            PatientID = request.form['PatientID']
            Date = request.form['Date']
            SugarLevelBeforeFood = request.form['SugarLevelBeforeFood']
            SugarLevelAfterFood = request.form['SugarLevelAfterFood']
            BP = request.form['BP']
            OxygenSaturation = request.form['OxygenSaturation']
            HeartRate = request.form['HeartRate']
            conn = get_db_connection(2)
            conn.execute('INSERT INTO DailyInputs (PatientID, Date, SugarLevelBeforeFood, SugarLevelAfterFood, BP, OxygenSaturation, HeartRate) VALUES (?, ?, ?, ?, ?, ?, ?)',
                         (PatientID, Date, SugarLevelBeforeFood, SugarLevelAfterFood, BP, OxygenSaturation, HeartRate))
            conn.commit()
            conn.close()
        
        elif form_type == 'medicineForm':
            PatientID = request.form['PatientID']
            MedicineName = request.form['MedicineName']
            Dosage = request.form['Dosage']
            DurationDays = request.form['DurationDays']
            DailyTime = request.form['DailyTime']
            conn = get_db_connection(2)
            conn.execute('INSERT INTO Medicine (PatientID, MedicineName, Dosage, DurationDays, DailyTime) VALUES (?, ?, ?, ?, ?)',
                         (PatientID, MedicineName, Dosage, DurationDays, DailyTime))
            conn.commit()
            conn.close()
        
        elif form_type == 'patientForm':
            Name = request.form['Name']
            DOB = request.form['DOB']
            Gender = request.form['Gender']
            Age = request.form['Age']
            BloodGroup = request.form['BloodGroup']
            Photo = request.files['Photo'].read()
            Contact = request.form['Contact']
            EmergencyContact = request.form['EmergencyContact']
            Address = request.form['Address']
            Disease = request.form.get('medicalproblems') == 'yes'
            Allergy = request.form.get('Allergy') == 'yes'
            Surgery = request.form.get('Surgery') == 'yes'
            Pregnancy = request.form.get('Pregnancy') == 'yes'
            conn = get_db_connection(2)
            conn.execute('''
                INSERT INTO Patient (Name, DOB, Gender, Age, BloodGroup, Photo, Contact, EmergencyContact, Address, medicalproblems, Allergy, Surgery, Pregnancy) 
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (Name, DOB, Gender, Age, BloodGroup, Photo, Contact, EmergencyContact, Address, Disease, Allergy, Surgery, Pregnancy))
            conn.commit()
            conn.close()
        
        elif form_type == 'allergyForm':
            PatientID = request.form['PatientID']
            AllergyName = request.form['AllergyName']
            AllergyArea = request.form['AllergyArea']
            AllergyEffect = request.form['AllergyEffect']
            AllergyType = request.form['AllergyType']
            conn = get_db_connection(2)
            conn.execute('INSERT INTO Allergies (PatientID, AllergyName, AllergyArea, AllergyEffect, AllergyType) VALUES (?, ?, ?, ?, ?)',
                         (PatientID, AllergyName, AllergyArea, AllergyEffect, AllergyType))
            conn.commit()
            conn.close()
        
        elif form_type == 'medicalProblemForm':
            PatientID = request.form['PatientID']
            DiseaseID = request.form['DiseaseID']
            DiseaseName = request.form['DiseaseName']
            Status = request.form['Status']
            Date = request.form['Date']
            conn = get_db_connection(2)
            conn.execute('INSERT INTO medicalproblems (DiseaseID,PatientID, DiseaseName, Status, Date) VALUES (?, ?, ?, ?, ?)',
                         (DiseaseID,PatientID, DiseaseName, Status, Date))
            conn.commit()
            conn.close()

      
        return redirect(url_for('profile',patient_id=PatientID))
    

@app.route('/show_history', methods=['GET'])
def show_history():
    patient_id = request.args.get('patient_id')
    conn = get_db_connection(1)
    cursor = conn.cursor()
    cursor.execute("SELECT id,name, age, gender FROM Details WHERE id=?", (patient_id,))
    patient = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if patient:
        return render_template('show_history.html', patient=patient)
    else:
        return "Patient not found", 404

if __name__ == '__main__':
    if not os.path.exists('static'):
        os.makedirs('static')
    def get_local_ip():
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
        return ip_address
    hosts=get_local_ip()
    initialize_database(app,1)
    initialize_database(app,2)
    app.run(host=hosts, port=5000)

import sqlite3
from flask import Flask
from flask.signals import request_started

def get_db_connection(database):
    if database == 1:
        # details
        conn = sqlite3.connect('Details.db')
        conn.row_factory = sqlite3.Row
        return conn
    elif database == 2:
        conn = sqlite3.connect('History.db')
        conn.row_factory = sqlite3.Row
        return conn

def initialize_database(sender, database, **extra):
    if database == 1:
        # patients
        conn = get_db_connection(1)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS details (
                id TEXT ,
                name TEXT ,
                age INTEGER ,
                gender TEXT ,   
                email TEXT ,
                password TEXT ,
                OTP TEXT
            )
        ''')
        conn.commit()
        cursor.close()
        conn.close()
    elif database == 2:
        conn = get_db_connection(2)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Pregnancy (
                PregnancyID INTEGER ,
                YearOfPregnancy INTEGER,
                DeliveryType TEXT CHECK (DeliveryType IN ('normal', 'c section', 'testube', 'not yet delivered')),
                Complicationbefore TEXT,
                Complicationafter TEXT,
                ChildGender TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Surgery (
                SurgeryID INTEGER ,
                PatientID INTEGER,
                SurgeryType TEXT,
                Date DATE,
                Outcome TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Vaccination (
                VaccinationID INTEGER ,
                PatientID INTEGER,
                VaccinationName TEXT,
                DateOfVaccination DATE,
                Dosage TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS DailyInputs (
                InputID INTEGER ,
                PatientID INTEGER,
                Date DATE,
                SugarLevelBeforeFood REAL,
                SugarLevelAfterFood REAL,
                BP INTEGER
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Medicine (
                MedicineID INTEGER ,
                PatientID INTEGER,
                MedicineName TEXT,
                Dosage TEXT,
                Quantity INTEGER,
                DurationDays INTEGER,
                DailyTime TEXT CHECK (DailyTime IN ('before meal', 'after meal'))
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Patient (
                PatientID INTEGER ,
                Name TEXT,
                DOB DATE,
                Gender TEXT,
                Age INTEGER,
                BloodGroup TEXT,
                Photo BLOB,
                Contact TEXT,
                EmergencyContact TEXT,
                Address TEXT,
                MedicalProblems BOOLEAN,
                Allergy BOOLEAN,
                Surgery BOOLEAN,
                Pregnancy BOOLEAN
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Allergies (
                AllergyID INTEGER ,
                PatientID INTEGER,
                AllergyName TEXT,
                AllergyArea TEXT,
                AllergyEffect TEXT,
                AllergyType TEXT CHECK (AllergyType IN ('food', 'drug'))
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS MedicalProblems (
                DiseaseID INTEGER ,
                PatientID INTEGER,
                DiseaseName TEXT,
                Status TEXT,
                Date DATE
            )
        ''')
        conn.commit()
        conn.close()

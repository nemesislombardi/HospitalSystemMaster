from models.doctor import Doctor
from models.patient import Patient
from models.hospital import Hospital

def getInt(text):
    while True:
        try:
            return int(input(text))
        except ValueError:
            print("Please enter a valid number.")

def getText(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Not be empty")


def showMenu():
    print("""
    
    ===== HOSPITAL MENU =====
    1. Add Doctor
    2. Add Patient
    3. Show All Doctors
    4. Show All Patients
    5. Create Appointment
    6. Show All Appointments
    0. Exit

    """)

def main():
    hospital = Hospital("City Hospital")

    while True:
        showMenu()

        choice = getInt("Enter choice: ")

        if choice == 1:
            doctorName = getText("Name: ")
            doctorSurname = getText("Surname: ")
            doctorAge = getInt("Age: ")

            while doctorAge < 18:
                print("Enter valid age, must be 18+.")
                doctorAge = getInt("Age: ")

            doctorSpecialization = getText("Specialization: ")
            doctorExperience = getText("Experience: ")


            while True:
                try:
                    doctorPhone = getText("Phone: ")
                    doctor = Doctor(doctorName, doctorSurname, doctorAge, doctorPhone, 0, doctorSpecialization, doctorExperience)
                    break
                except ValueError as e:
                    print(e)

            hospital.addDoctor(doctor)


        elif choice == 2:
            patientName = getText("Name: ")
            patientSurname = getText("Surname: ")
            patientAge = getInt("Age: ", 0)
            
            while patientAge < 0:
                print("Age cannot be negative.")
                patientAge = getInt("Age: ")

            medicalHistory = input("Medical History (leave empty if none): ").strip()
            if not medicalHistory:
                medicalHistory = "None"

            while True:
                try:
                    patientPhone = getText("Phone: ")
                    patientBlood = getText("Blood Group: ")
                    patient = Patient(patientName, patientSurname, patientAge, patientPhone, 0, patientBlood, medicalHistory)
                    break
                except ValueError as e:
                    print(e)

            hospital.addPatient(patient)
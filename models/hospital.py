from models.appointment import Appointment

class Hospital:
    def __init__(self, name):
        self.name = name
        self.doctors = []
        self.patients = []
        self.appointments = []

    def addDoctor(self, doctor):
        doctor.doctorID = len(self.doctors) + 1
        self.doctors.append(doctor)
        print(f"Doctor {doctor.name} {doctor.surname} added. ID: {doctor.doctorID}")

    def addPatient(self, patient):
        patient.patientID = len(self.patients) + 1
        self.patients.append(patient)
        print(f"Patient {patient.name} {patient.surname} added. ID: {patient.patientID}")

    def showDoctors(self):
        if not self.doctors:
            print("No doctors found.")
            return
        for doctor in self.doctors:
            doctor.showInfo()
            print("=" * 30)

    def showPatients(self):
        if not self.patients:
            print("No patients found.")
            return
        for patients in self.patients:
            patients.showInfo()
            print("=" * 30)

    def createAppointment(self, doctorID, patientID, date):
        doctor = None
        patient = None

        for x in self.doctors:
            if x.doctorID == doctorID:
                doctor = x

        for x in self.patients:
            if x.patientID == patientID:
                patient = x

        if doctor is None:
            print("Doctor not found.")
            return
        if patient is None:
            print("Patient not found.")
            return

        appointmentID = len(self.appointments) + 1
        appointment = Appointment(appointmentID, doctor, patient, date)
        self.appointments.append(appointment)
        print(f"Appointment created. ID: {appointmentID}")


    def showAppointments(self):
        if not self.appointments:
            print("No appointments found.")
        else:
            print("Appointments") 
            print("-" *30)
            for appointment in self.appointments:
                appointment.showInfo()
                print("=" * 30)
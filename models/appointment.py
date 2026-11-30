from datetime import datetime


class Appointment():
    def __init__(self, appointmentID, doctorID, patientID, date):
        self.appointmentID = appointmentID
        self.doctor = doctorID
        self.patient = patientID
        self.date = date

    def showInfo(self):
        print(f"Appointment ID: {self.appointmentID}")
        print(f"Doctor: {self.doctor.name} {self.doctor.surname}")
        print(f"Patient: {self.patient.name} {self.patient.surname}")
        print(f"{self.date}")


    @staticmethod
    def validateDate(day, month, year, hour, minute):
        try:
            appointmentDate = datetime(year, month, day, hour, minute)
        except ValueError:
            raise ValueError("Invalid date or time.")

        if appointmentDate < datetime.now():
            raise ValueError("Date cannot be in the past.")

        return f"Date: {day:02d}.{month:02d}.{year} Clock: {hour:02d}:{minute:02d}"



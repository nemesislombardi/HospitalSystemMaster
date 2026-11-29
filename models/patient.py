from models.person import Person

class Patient(Person):
    def __init__(self, name, surname, age, phone, patientID, bloodGroup, medicalHistory):
        super().__init__(name, surname, age, phone)
        self.patientID = patientID # public
        self._bloodGroup = self.validateBloodGroup(bloodGroup) # protected
        self.__medicalHistory = medicalHistory # private

    def validateBloodGroup(self, blood):
        bloodGroups = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
        blood = blood.upper().strip()

        if blood not in bloodGroups:
            print("Invalid blood group. Please enter valid one.")
            raise ValueError("Valid Blood Group: A+ / A- / B+ / B- / AB+ / AB- / O+ / O-")
        return blood

    def showInfo(self):
        super().showInfo()
        print("Patient Information")
        print("-" *30)
        print(f"Patient ID: {self.patientID}")
        print(f"Blood Group: {self._bloodGroup}")
        print(f"Medical History: {self.getMedicalHistory()}")

    def getMedicalHistory(self):
        return self.__medicalHistory

    def updateMedicalHistory(self, newHistory):
        self.__medicalHistory = newHistory
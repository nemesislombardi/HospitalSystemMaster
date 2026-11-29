
class Person:
    def __init__(self, name, surname, age, phone):
        self.name = name
        self.surname = surname
        self.age = age
        self.phone = self.validatePhone(phone)

    def validatePhone(self, phone):
        digits = phone.replace("-", "").replace(" ", "")
        prefixs = ["050", "055", "010", "099", "060", "070", "077"]

        if not digits.isdigit() or len(digits) != 10:
            raise ValueError("Phone must contain 10 digits.")
        if digits[:3] not in prefixs:
            raise ValueError("Invalid operator prefix.")
        return phone

    def showInfo(self):
        print(f"Name: {self.name}")
        print(f"Surname: {self.surname}")
        print(f"Age: {self.age}")
        print(f"Phone: {self.phone}")
# 🏥 HospitalSystemMaster

A simple console-based **Hospital Management System** written in Python, built to practice **Object-Oriented Programming** concepts. 🐍

---

## ✨ Features

- 👨‍⚕️ **Add Doctor**: name, surname, age, specialization, experience, phone
- 🧑‍🤝‍🧑 **Add Patient**: personal info, blood group, medical history
- 📋 **Show All Doctors / Patients**
- 📅 **Create Appointment**: pick a doctor, a patient, a date and time
- 🗓️ **Show All Appointments**
- 🔢 **Automatic IDs** for doctors, patients and appointments
- ✅ **Input validation** everywhere (see below)

---

## 🗂️ Project Structure

```
HospitalSystemMaster/
├── main.py              🚀 Menu and user input
└── models/
    ├── person.py        🧍 Base class
    ├── doctor.py        👨‍⚕️ Inherits from Person
    ├── patient.py       🤒 Inherits from Person
    ├── appointment.py   📅 Links a doctor and a patient
    └── hospital.py      🏥 Manages all lists
```

---

## 🧠 OOP Concepts Used

| Concept | Where 🔍 |
|---|---|
| 🧬 **Inheritance** | `Doctor` and `Patient` inherit from `Person` |
| 🔁 **Polymorphism / Overriding** | Each class has its own `showInfo()` |
| 📞 **`super()`** | `super().__init__()` and `super().showInfo()` |
| 🔒 **Encapsulation** | `Patient`: public `patientID`, protected `_bloodGroup`, private `__medicalHistory` |
| ⚙️ **Static method** | `Appointment.validateDate()` |
| 🧩 **Composition** | `Appointment` holds a `Doctor` and a `Patient` object |

---

## 🛡️ Validation Rules

- 📱 **Phone**: exactly 10 digits, valid operator prefix (`050`, `055`, `010`, `099`, `060`, `070`, `077`)
- 🩸 **Blood group**: `A+ / A- / B+ / B- / AB+ / AB- / O+ / O-`
- 🎂 **Doctor age**: 18 - 65
- 🎂 **Patient age**: 0 - 120
- ⏰ **Appointment date**:
  - ❌ Not in the past
  - ❌ Not more than 7 days ahead
  - ❌ Must be a real date and time (no 31.02, no 25:00)
- 📝 **Text fields** cannot be empty

---

## ▶️ How to Run

1. Make sure **Python 3** is installed 🐍
2. Clone or download the project 📥
3. Open a terminal in the project folder (where `main.py` is) 💻
4. Run:

```bash
python main.py
```

> ⚠️ `main.py` must be **outside** the `models/` folder, next to it.

---

## 📟 Menu Preview

```
===== HOSPITAL MENU =====
1. Add Doctor
2. Add Patient
3. Show All Doctors
4. Show All Patients
5. Create Appointment
6. Show All Appointments
0. Exit
```

---

## 🔮 Future Ideas

- 🗑️ Delete doctors, patients and appointments
- ✏️ Update medical history from the menu
- 💾 Save data to a file or database
- 🔍 Search by name or ID

---

Made with ❤️ and Python 🐍

class Patient:
    def __init__(self, patient_id, name, age, gender, phone, address):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone
        self.address = address
class Doctor:
    def __init__(self, doctor_id, name, age, gender, specialization, phone, available_days):
        self.doctor_id = doctor_id
        self.name = name
        self.age = age
        self.gender = gender
        self.specialization = specialization
        self.phone = phone
        self.available_days = available_days
class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, date, time, reason, status):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date
        self.time = time
        self.reason = reason
        self.status = status
class MedicalRecord:
    def __init__(self, record_id, patient_id, doctor_id, diagnosis, symptoms, prescription, date):
        self.record_id = record_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.diagnosis  = diagnosis
        self.symptoms = symptoms
        self.prescription = prescription
        self.date = date
class Payment:
    def __init__(self, payment_id, patient_id, appointment_id, amount, p_method, p_date, status):
        self.payment_id = payment_id
        self.patient_id = patient_id
        self.appointment_id = appointment_id
        self.amount = amount
        self.payment_method = p_method
        self.payment_date = p_date
        self.status = status



patients = []
doctors = []
appointments = []
medical_records = []
payments = []


def save_patients():
    file = open("patients.txt", "w")

    for patient in patients:
        file.write(
            str(patient.patient_id) + "," +
            patient.name + "," +
            str(patient.age) + "," +
            patient.gender + "," +
            patient.phone + "," +
            patient.address + "\n"
        )

    file.close()

def load_patients():
    try:
        file = open("patients.txt", "r")

        for line in file:
            data = line.strip().split(",")

            patient_id = int(data[0])
            name = data[1]
            age = data[2]
            gender = data[3]
            phone = data[4]
            address = data[5]

            patient = Patient(
                patient_id, name, age, gender, phone, address
            )

            patients.append(patient)

        file.close()

    except FileNotFoundError:
        print("Patient file not found. Starting with an empty patient list.")

def save_doctors():
    file = open("doctors.txt", "w")

    for doctor in doctors:
        file.write(
            str(doctor.doctor_id) + "," +
            doctor.name + "," +
            str(doctor.age) + "," +
            doctor.gender + "," +
            doctor.specialization + "," +
            doctor.phone + "," +
            doctor.available_days + "\n"
        )

    file.close()

def load_doctors():
    try:
        file = open("doctors.txt", "r")

        for line in file:
            data = line.strip().split(",")

            doctor_id = int(data[0])
            name = data[1]
            age = data[2]
            gender = data[3]
            specialization = data[4]
            phone = data[5]
            available_days = data[6]

            doctor = Doctor(
                doctor_id, name, age, gender,
                specialization, phone, available_days
            )

            doctors.append(doctor)

        file.close()

    except FileNotFoundError:
        print("Doctor file not found. Starting with an empty doctor list.")

def save_appointments():
    file = open("appointments.txt", "w")

    for appointment in appointments:
        file.write(
            str(appointment.appointment_id) + "," +
            str(appointment.patient_id) + "," +
            str(appointment.doctor_id) + "," +
            appointment.date + "," +
            appointment.time + "," +
            appointment.reason + "," +
            appointment.status + "\n"
        )

    file.close()

def save_appointments():
    file = open("appointments.txt", "w")

    for appointment in appointments:
        file.write(
            str(appointment.appointment_id) + "," +
            str(appointment.patient_id) + "," +
            str(appointment.doctor_id) + "," +
            appointment.date + "," +
            appointment.time + "," +
            appointment.reason + "," +
            appointment.status + "\n"
        )

    file.close()

def load_appointments():
    try:
        file = open("appointments.txt", "r")

        for line in file:
            data = line.strip().split(",")

            appointment_id = int(data[0])
            patient_id = int(data[1])
            doctor_id = int(data[2])
            date = data[3]
            time = data[4]
            reason = data[5]
            status = data[6]

            appointment = Appointment(
                appointment_id, patient_id, doctor_id,
                date, time, reason, status
            )

            appointments.append(appointment)

        file.close()

    except FileNotFoundError:
        print("Appointment file not found. Starting with an empty appointment list.")

def save_medical_records():
    file = open("medical_records.txt", "w")

    for record in medical_records:
        file.write(
            str(record.record_id) + "," +
            str(record.patient_id) + "," +
            str(record.doctor_id) + "," +
            record.diagnosis + "," +
            record.symptoms + "," +
            record.prescription + "," +
            record.date + "\n"
        )

    file.close()

def load_medical_records():
    try:
        file = open("medical_records.txt", "r")

        for line in file:
            data = line.strip().split(",")

            record_id = int(data[0])
            patient_id = int(data[1])
            doctor_id = int(data[2])
            diagnosis = data[3]
            symptoms = data[4]
            prescription = data[5]
            date = data[6]

            record = MedicalRecord(
                record_id, patient_id, doctor_id,
                diagnosis, symptoms, prescription, date
            )

            medical_records.append(record)

        file.close()

    except FileNotFoundError:
        print("Medical records file not found. Starting with an empty records list.")

def save_payments():
    file = open("payments.txt", "w")

    for payment in payments:
        file.write(
            str(payment.payment_id) + "," +
            str(payment.patient_id) + "," +
            str(payment.appointment_id) + "," +
            str(payment.amount) + "," +
            payment.payment_method + "," +
            payment.payment_date + "," +
            payment.status + "\n"
        )

    file.close()

def load_payments():
    try:
        file = open("payments.txt", "r")

        for line in file:
            data = line.strip().split(",")

            payment_id = int(data[0])
            patient_id = int(data[1])
            appointment_id = int(data[2])
            amount = float(data[3])
            payment_method = data[4]
            payment_date = data[5]
            status = data[6]

            payment = Payment(
                payment_id, patient_id, appointment_id,
                amount, payment_method, payment_date, status
            )

            payments.append(payment)

        file.close()

    except FileNotFoundError:
        print("Payment file not found. Starting with an empty payment list.")




def register_patient():
    print("\n========== PATIENT REGISTRATION ==========")

    if len(patients) == 0:
        patient_id = 1
    else:
        patient_id = patients[-1].patient_id + 1

    name = input("Enter your name: ")
    while True:
        age = input("Enter your age: ")

        if age.isdigit():
            age = int(age)

            if age > 0:
                break
            else:
                print("Age must be greater than 0.")

        else:
            print("Please enter a valid number.")
    gender = input("Enter patient gender: ")
    phone = input("Enter phone number: ")
    address = input("Enter patient address: ")

    patient = Patient(patient_id, name, age, gender, phone, address)
    patients.append(patient)
    save_patients()
    print("Patient registered successfully!")

def display_patients():
    print("\n========== REGISTERED PATIENTS ==========")
    
    if len(patients) == 0:
        print("No patients registered yet.")
    else:
        for patient in patients:
            print("--------------------------------")
            print("Patient ID:", patient.patient_id)
            print("Name:", patient.name)
            print("Age:", patient.age)
            print("Gender:", patient.gender)
            print("Phone:", patient.phone)
            print("Address:", patient.address)

def search_patient():
    print("\n========== SEARCH PATIENT ==========")

    search_id = input("Enter patient ID: ")

    found = False

    for patient in patients:
        if patient.patient_id == int(search_id):
            print("\nPatient Found!")
            print("Patient ID:", patient.patient_id)
            print("Name:", patient.name)
            print("Age:", patient.age)
            print("Gender:", patient.gender)
            print("Phone:", patient.phone)
            print("Address:", patient.address)

            found = True
    if found == False:
        print("Patient not found.")

def update_patient():
    print("\n========== UPDATE PATIENT ==========")

    update_id = input("Enter patient ID: ")

    found = False

    for patient in patients:
        if patient.patient_id == int(update_id):
            print("\nPatient found!")
            print("Enter new information:")

            patient.name = input("New name: ")
            patient.age = input("New age: ")
            patient.gender = input("New gender: ")
            patient.phone = input("New phone number: ")
            patient.address = input("New address: ")

            save_patients()
            print("\nPatient information updated successfully!")

            found = True
            break

    if found == False:
        print("Patient not found.")

def delete_patient():
    print("\n========== DELETE PATIENT ==========")

    delete_id = int(input("Enter patient ID: "))

    found = False

    for patient in patients:
        if patient.patient_id == delete_id:
            patients.remove(patient)
            save_patients()
            print("\nPatient deleted successfully!")
            found = True
            break
    if found == False:
        print("Patient not found.")

def patient_menu():
    while True:
        print("\n========== PATIENT MANAGEMENT ==========")
        print("1. Register New Patient")
        print("2. Display All Patients")
        print("3. Search Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Return to Main Menu")

        patient_choice = input("Enter your choice: ")

        if patient_choice == "1":
            register_patient()

        elif patient_choice == "2":
            display_patients()

        elif patient_choice == "3":
            search_patient()

        elif patient_choice == "4":
            update_patient()

        elif patient_choice == "5":
            delete_patient()

        elif patient_choice == "6":
            break

        else:
            print("Invalid choice. Please try again.")



def register_doctor():
    print("\n========== DOCTOR REGISTRATION ==========")

    if len(doctors) == 0:
        doctor_id = 1
    else:
        doctor_id = doctors[-1].doctor_id + 1
    
    name = input("Enter doctor name: ")
    while True:
        age = input("Enter your age: ")

        if age.isdigit():
            age = int(age)

            if age > 0:
                break
            else:
                print("Age must be greater than 0.")

        else:
            print("Please enter a valid number.")
    gender = input("Enter doctor gender: ")
    specialization = input("Enter specialization: ")
    phone = input("Enter phone number: ")
    available_days = input("Enter available days: ")

    doctor = Doctor(doctor_id, name, age, gender, specialization, phone, available_days)
    doctors.append(doctor)
    save_doctors()
    print("\nDoctor registered successfully!")
    print("Doctor ID:", doctor_id)

def display_doctors():
    print("")

    if len(doctors) == 0:
        print("No doctors registered yet.")
    else:
        for doctor in doctors:
            print("--------------------------------")
            print("Doctor ID:", doctor.doctor_id)
            print("Name:", doctor.name)
            print("Age:", doctor.age)
            print("Gender:", doctor.gender)
            print("Specialization:", doctor.specialization)
            print("Phone:", doctor.phone)
            print("Available Days:", doctor.available_days)

def search_doctor():
    search_id = input("Enter doctor ID: ")
    found = False

    for doctor in doctors:
        if doctor.doctor_id == int(search_id):
            print("\nDoctor Found!")
            print("Doctor ID:", doctor.doctor_id)
            print("Name:", doctor.name)
            print("Age:", doctor.age)
            print("Gender:", doctor.gender)
            print("Specialization:", doctor.specialization)
            print("Phone:", doctor.phone)
            print("Available Days:", doctor.available_days)

            found = True
            break
    if found == False:
        print("Doctor not found.")

def update_doctor():
    print("\n========== UPDATE DOCTOR ==========")

    update_id = int(input("Enter doctor ID: "))
    found = False

    for doctor in doctors:
        if doctor.doctor_id == update_id:
            print("\nDoctor found!")
            print("Enter new information:")

            doctor.name = input("New name: ")
            doctor.age = input("New age: ")
            doctor.gender = input("New gender: ")
            doctor.specialization = input("New specialization: ")
            doctor.phone = input("New phone number: ")
            doctor.available_days = input("New available days: ")

            save_doctors()
            print("\nDoctor information updated successfully!")

            found = True
    if found == False:
        print("Doctor not found.")

def delete_doctor():
    print("\n========== DELETE DOCTOR ==========")

    delete_id = int(input("Enter doctor ID: "))
    found = False

    for doctor in doctors:
        if doctor.doctor_id == delete_id:
            doctors.remove(doctor)
            save_doctors()
            print("\nDoctor deleted successfully!")

            found = True
            break
    if found == False:
        print("Doctor not found.")

def doctor_menu():
    while True:
        print("\n========== DOCTOR MANAGEMENT ==========")
        print("1. Register New Doctor")
        print("2. Display All Doctors")
        print("3. Search Doctor")
        print("4. Update Doctor")
        print("5. Delete Doctor")
        print("6. Return to Main Menu")

        doctor_choice = input("Enter your choice: ")

        if doctor_choice == "1":
            register_doctor()

        elif doctor_choice == "2":
            display_doctors()

        elif doctor_choice == "3":
            search_doctor()
        elif doctor_choice == "4":
            update_doctor()

        elif doctor_choice == "5":
            delete_doctor()

        elif doctor_choice == "6":
            break

        else:
            print("Invalid choice. Please try again.")



def schedule_appointment():
    print("\n========== SCHEDULE APPOINTMENT ==========")

    appointment_id = len(appointments) + 1

    patient_id = int(input("Enter patient ID: "))
    doctor_id = int(input("Enter doctor ID: "))

    patient_found = False
    doctor_found = False

    for patient in patients:
        if patient.patient_id == patient_id:
            patient_found = True
    for doctor in doctors:
        if doctor.doctor_id == doctor_id:
            doctor_found = True
    
    if patient_found == False:
        print("Patient not found.")
    elif doctor_found == False:
        print("Doctor not found.")
    else:
        date = input("Enter appointment date: ")
        time = input("Enter appointment time: ")
        reason = input("Enter appointment reason: ")

        status = "Scheduled"

        appointment = Appointment(appointment_id, patient_id, doctor_id, date, time, reason, status)
        appointments.append(appointment)
        save_appointments()
        print("\nAppointment scheduled successfully!")
        print("Appointment ID:", appointment_id)

def display_appointment():
    print("\n========== ALL APPOINTMENTS ==========")

    if len(appointments) == 0:
        print("No appointments scheduled yet.")
    else:
        for appointment in appointments:

            patient_name = "Unknown"
            doctor_name = "Unknown"

            for patient in patients:
                if patient.patient_id == appointment.patient_id:
                    patient_name = patient.name
            
            for doctor in doctors:
                if doctor.doctor_id == appointment.doctor_id:
                    doctor_name = doctor.name

            print("--------------------------------")
            print("Appointment ID:", appointment.appointment_id)
            print("Patient Name:", patient_name)
            print("Doctor Name:", doctor_name)
            print("Date:", appointment.date)
            print("Time:", appointment.time)
            print("Reason:", appointment.reason)
            print("Status:", appointment.status)

def search_appointment():
    print("\n========== SEARCH APPOINTMENT ==========")
    search_id = int(input("Enter appointment ID: "))

    found = False

    for appointment in appointments:
        if appointment.appointment_id == search_id:

            patient_name = "Unknown"
            doctor_name = "Unknown"

            for patient in patients:
                if patient.patient_id == appointment.patient_id:
                    patient_name = patient.name
            
            for doctor in doctors:
                if doctor.doctor_id == appointment.doctor_id:
                    doctor_name = doctor.name

            print("\nAppointment Found!")
            print("Appointment ID:", appointment.appointment_id)
            print("Patient Name:", patient_name)
            print("Doctor Name:", doctor_name)
            print("Date:", appointment.date)
            print("Time:", appointment.time)
            print("Reason:", appointment.reason)
            print("Status:", appointment.status)

            found = True
    if found == False:
        print("Appointment not found")

def update_appointment():
    print("\n========== SEARCH APPOINTMENT ==========")

    update_id = int(input("Enter appointment ID: "))
    found = False

    for appointment in appointments:
        if appointment.appointment_id == update_id:
            print("\nAppointment found!")
            print("Enter new information:")

            appointment.date = input("New date: ")
            appointment.time = input("New time: ")
            appointment.reason = input("New reason: ")

            save_appointments()
            print("\nAppointment updated successfully!")

            found = True
            break
    if found == False:
        print("Appointment not found")

def cancel_appointment():
    print("\n========== CANCEL APPOINTMENT ==========")

    cancel_id = int(input("Enter appointment ID: "))
    found = False

    for appointment in appointments:
        if appointment.appointment_id == cancel_id:
            appointment.status = "Cancelled"
            save_appointments()
            print("\nAppointment cancelled successfully!")

            found = True
            break
    if found == False:
        print("Appointment not found")

def appointment_menu():
    while True:
        print("\n========== APPOINTMENT MANAGEMENT ==========")
        print("1. Schedule New Appointment")
        print("2. Display All Appointments")
        print("3. Search Appointment")
        print("4. Update Appointment")
        print("5. Cancel Appointment")
        print("6. Return to Main Menu")

        appointment_choice = input("Enter your choice: ")

        if appointment_choice == "1":
            schedule_appointment()

        elif appointment_choice == "2":
            display_appointment()

        elif appointment_choice == "3":
            search_appointment()

        elif appointment_choice == "4":
            update_appointment()

        elif appointment_choice == "5":
            cancel_appointment()

        elif appointment_choice == "6":
            break

        else:
            print("Invalid choice. Please try again.")



def delete_medical_record():
    print("\n========== DELETE MEDICAL RECORD ==========")

    delete_id = int(input("Enter record ID: "))
    found = False

    for record in medical_records:
        if record.record_id == delete_id:
            medical_records.remove(record)
            save_medical_records()
            print("\nMedical record deleted successfully!")
            found = True
            break
    if found == False:
        print("No medical record found")

def update_medical_record():
    print()

    update_id = int(input("Enter record ID: "))
    found = False

    for record in medical_records:
        if record.record_id == update_id:
            print("\nMedical record found!")
            print("Enter new information:")

            record.diagnosis = input("New diagnosis: ")
            record.symptoms = input("New symptoms: ")
            record.prescription = input("New prescription: ")
            record.date = input("New date: ")

            save_medical_records()
            print("\nMedical record updated successfully!")

            found = True
            break

    if found == False:
        print("Medical record not found.")

def search_medical_record():
    print()
    
    search_id = int(input("Enter record ID: "))
    found = False

    for record in medical_records:
        if record.record_id == search_id:
            patient_name = "Unknown"
            doctor_name = "Unknown"

            for patient in patients:
                if patient.patient_id == record.patient_id:
                    patient_name = patient.name
            for doctor in doctors:
                if doctor.doctor_id == record.doctor_id:
                    doctor_name = doctor.name

            print("\nMedical Record Found!")
            print("Record ID:", record.record_id)
            print("Patient Name:", patient_name)
            print("Doctor Name:", doctor_name)
            print("Diagnosis:", record.diagnosis)
            print("Symptoms:", record.symptoms)
            print("Prescription:", record.prescription)
            print("Date:", record.date)

            found = True
            break

    if found == False:
        print("Medical record not found.")

def display_medical_record():
    print("\n========== ALL MEDICAL RECORDS ==========")

    if len(medical_records) == 0:
        print("No medical records found")
    else:
        for record in medical_records:
            patient_name = "Unknown"
            doctor_name = "Unknown"

            for patient in patients:
                if patient.patient_id == record.patient_id:
                    patient_name = patient.name
            for doctor in doctors:
                if doctor.doctor_id == record.doctor_id:
                    doctor_name = doctor.name
            
            print("--------------------------------")
            print("Record ID:", record.record_id)
            print("Patient Name:", patient_name)
            print("Doctor Name:", doctor_name)
            print("Diagnosis:", record.diagnosis)
            print("Symptoms:", record.symptoms)
            print("Prescription:", record.prescription)
            print("Date:", record.date)

def creat_medical_record():
    print("\n========== CREATE MEDICAL RECORD ==========")

    if len(medical_records) == 0:
        record_id = 1
    else:
        record_id = medical_records[-1].record_id + 1
    
    patient_id = int(input("Enter patient ID: "))
    doctor_id = int(input("Enter doctor ID: "))

    patient_found = False
    doctor_found = False

    for patient in patients:
        if patient.patient_id == patient_id:
            patient_found = True
    for doctor in doctors:
        if doctor.doctor_id == doctor_id:
            doctor_found = True
    
    if patient_found == False:
        print("Patient not found")
    elif doctor_found == False:
        print("Doctor not found")
    else:
        diagnosis = input("Enter diagnosis: ")
        symptoms = input("Enter symptoms: ")
        prescription = input("Enter prescription: ")
        date = input("Enter date: ")

        record = MedicalRecord(record_id, patient_id, doctor_id, diagnosis, symptoms, prescription, date)

        medical_records.append(record)
        save_medical_records()
        print("\nMedical record created successfully!")
        print("Record ID:", record_id)

def medical_record_menu():
    while True:
        print("\n========== MEDICAL RECORDS MANAGEMENT ==========")
        print("1. Create Medical Record")
        print("2. Display All Medical Records")
        print("3. Search Medical Record")
        print("4. Update Medical Record")
        print("5. Delete Medical Record")
        print("6. Return to Main Menu")

        record_choice = input("Enter your choice: ")

        if record_choice == "1":
            creat_medical_record()
        elif record_choice == "2":
            display_medical_record()
        elif record_choice == "3":
            search_medical_record()
        elif record_choice == "4":
            update_medical_record()
        elif record_choice == "5":
            delete_medical_record()
        elif record_choice == "6":
            break
        else:
            print("Invalid choice. Please try again")


def payment_menu():
    while True:
        print("\n========== PAYMENT MANAGEMENT ==========")
        print("1. Register New Payment")
        print("2. Display All Payments")
        print("3. Search Payment")
        print("4. Update Payment")
        print("5. Delete Payment")
        print("6. Return to Main Menu")

        payment_choice = input("Enter your choice: ")

        if payment_choice == "1":
            register_payment()

        elif payment_choice == "2":
            display_payments()

        elif payment_choice == "3":
            search_payment()

        elif payment_choice == "4":
            update_payment()

        elif payment_choice == "5":
            delete_payment()

        elif payment_choice == "6":
            break

        else:
            print("Invalid choice. Please try again.")

def register_payment():
    print("\n========== REGISTER PAYMENT ==========")

    if len(payments) == 0:
        payment_id = 1
    else:
        payment_id = payments[-1].payment_id + 1
    
    patient_id = int(input("Enter patient ID: "))
    appointment_id = int(input("Enter appointment ID: "))

    patient_found = False
    appointment_found = False

    for patient in patients:
        if patient.patient_id == patient_id:
            patient_found = True

    for appointment in appointments:
        if appointment.appointment_id == appointment_id:
            if appointment.patient_id == patient_id:
                appointment_found = True
    
    if patient_found == False:
        print("Patient not found.")

    elif appointment_found == False:
        print("Appointment not found for this patient.")

    else:
        while True:
            amount = input("Enter payment amount: ")

            try:
                amount = float(amount)

                if amount > 0:
                    break
                else:
                    print("Amount must be greater than 0.")

            except ValueError:
                print("Please enter a valid number.")
        payment_method = input("Enter payment method (Cash/Card): ")
        payment_date = input("Enter payment date: ")
        status = input("Enter payment status (Paid/Unpaid): ")

        payment = Payment(
            payment_id, patient_id, appointment_id,
            amount, payment_method, payment_date, status
        )

        payments.append(payment)
        save_payments()
        print("\nPayment registered successfully!")
        print("Payment ID:", payment_id)

def display_payments():
    print("\n========== ALL PAYMENTS ==========")

    if len(payments) == 0:
        print("No payments found.")

    else:
        for payment in payments:
            patient_name = "Unknown"

            for patient in patients:
                if patient.patient_id == payment.patient_id:
                    patient_name = patient.name

            print("\nPayment ID:", payment.payment_id)
            print("Patient Name:", patient_name)
            print("Patient ID:", payment.patient_id)
            print("Appointment ID:", payment.appointment_id)
            print("Amount:", payment.amount)
            print("Payment Method:", payment.payment_method)
            print("Payment Date:", payment.payment_date)
            print("Status:", payment.status)
            print("--------------------------------")

def search_payment():
    print("\n========== SEARCH PAYMENT ==========")

    search_id = int(input("Enter Payment ID: "))

    found = False

    for payment in payments:
        if payment.payment_id == search_id:
            found = True

            patient_name = "Unknown"

            for patient in patients:
                if patient.patient_id == payment.patient_id:
                    patient_name = patient.name

            print("\nPayment ID:", payment.payment_id)
            print("Patient Name:", patient_name)
            print("Patient ID:", payment.patient_id)
            print("Appointment ID:", payment.appointment_id)
            print("Amount:", payment.amount)
            print("Payment Method:", payment.payment_method)
            print("Payment Date:", payment.payment_date)
            print("Status:", payment.status)

    if found == False:
        print("Payment not found.")

def update_payment():
    print("\n========== UPDATE PAYMENT ==========")

    update_id = int(input("Enter Payment ID: "))

    found = False

    for payment in payments:
        if payment.payment_id == update_id:
            found = True

            print("\n1. Update Amount")
            print("2. Update Payment Method")
            print("3. Update Payment Date")
            print("4. Update Payment Status")

            choice = input("Choose what to update: ")

            if choice == "1":
                while True:
                    new_amount = input("Enter new amount: ")

                    try:
                        new_amount = float(new_amount)

                        if new_amount > 0:
                            payment.amount = new_amount
                            break
                        else:
                            print("Amount must be greater than 0.")

                    except ValueError:
                        print("Please enter a valid number.")

            elif choice == "2":
                payment.payment_method = input("Enter new payment method: ")

            elif choice == "3":
                payment.payment_date = input("Enter new payment date: ")

            elif choice == "4":
                payment.status = input("Enter new payment status: ")

            else:
                print("Invalid choice.")
                return

            print("\nPayment updated successfully!")
            save_payments()
            break

    if found == False:
        print("Payment not found.")

def delete_payment():
    print("\n========== DELETE PAYMENT ==========")

    delete_id = int(input("Enter Payment ID: "))

    found = False

    for payment in payments:
        if payment.payment_id == delete_id:
            found = True

            confirm = input("Are you sure you want to delete this payment? (yes/no): ")

            if confirm.lower() == "yes":
                payments.remove(payment)
                save_payments()
                print("\nPayment deleted successfully!")

            else:
                print("Deletion cancelled.")

            break

    if found == False:
        print("Payment not found.")



load_patients()
load_doctors()
load_appointments()
load_medical_records()
load_payments()

while True:
    print("\n========================================")
    print("       HOSPITAL MANAGEMENT SYSTEM")
    print("========================================")

    print("1. Patient Management")
    print("2. Doctor Management")
    print("3. Appointment Management")
    print("4. Medical Records")
    print("5. Payment Management")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        patient_menu()

    elif choice == "2":
        doctor_menu()

    elif choice == "3":
        appointment_menu()

    elif choice == "4":
        medical_record_menu()

    elif choice == "5":
        payment_menu()

    elif choice == "6":
        print("Thank you for using our system!")
        break

    else:
        print("Invalid choice. Please try again.")
import datetime
import random
import sys
import csv
import os

class HospitalManager:
    def __init__(self):
        self.patients ={
            "P1001": {
                "name": "Rajesh Kumar",
                "age": "45",
                "type": "OPD",
                "history": ["Diagnosis: Hypertension by Dr. Shail"],
                "bill": 500,
                "medicine_prescribed": ["Amlodipine", "Aspirin"],
                "lab_requests": []
            },
            "P1002": {
                "name": "Priya Sharma",
                "age": "32",
                "type": "IPD",
                "history": ["Diagnosis: Diabetes by Dr. Sambhav"],
                "bill": 1200,
                "medicine_prescribed": [],
                "lab_requests": ["Blood Test (Full Body)"]
            },
            "P1003": {
                "name": "Amit Patel",
                "age": "28",
                "type": "OPD",
                "history": [],
                "bill": 0,
                "medicine_prescribed": ["Paracetamol"],
                "lab_requests": []
            },
            "P1004": {
                "name": "Sneha Desai",
                "age": "55",
                "type": "IPD",
                "history": ["Diagnosis: Arthritis by Dr. Karan"],
                "bill": 1500,
                "medicine_prescribed": ["Morphine", "Betamethasone"],
                "lab_requests": ["X-Ray"]
            },
            "P1005": {
                "name": "Vikram Singh",
                "age": "38",
                "type": "OPD",
                "history": ["Diagnosis: Anxiety by Dr. Tanya"],
                "bill": 1000,
                "medicine_prescribed": ["Domperidone"],
                "lab_requests": []
            }
        }
        self.doctors = { 
            "DR1001": {"name": "Dr. Shail", "specialization": "Cardiology", "fee": 500},
            "DR1002": {"name": "Dr. Muskan", "specialization": "General", "fee": 300},
            "DR1003": {"name": "Dr. Samarth", "specialization": "Dermatology", "fee": 200},
            "DR1004": {"name": "Dr. Sambhav", "specialization": "Endocrinology", "fee": 500},
            "DR1005": {"name": "Dr. Jhanvi", "specialization": "Neurology", "fee": 1000},
            "DR1006": {"name": "Dr.Mannan", "specialization": "Obstetrics & Gynecology (OB/GYN)", "fee": 700},
            "DR1007": {"name": "Dr. Karan", "specialization": "Orthopedic Surgery", "fee": 1000},
            "DR1008": {"name": "Dr. Vivek", "specialization": "Otolaryngology (ENT)", "fee": 500},
            "DR1009": {"name": "Dr. Tanya", "specialization": "Psychiatry", "fee": 1000},
            "DR1010": {"name": "Dr. Shruti", "specialization": "Urology", "fee": 800}
        }
        self.inventory = {
            "Paracetamol": {"qty": 100, "price": 10},
            "Amoxicillin": {"qty": 50, "price": 50},
            "Bandages": {"qty": 200, "price": 5},
            "Aspirin": {"qty": 70, "price": 10},
            "Omeprazole": {"qty": 84, "price": 22},
            "Amlodipine": {"qty": 56, "price": 12},
            "Apixaban": {"qty": 92, "price": 7},
            "Dexamethasone": {"qty": 59, "price": 25},
            "Atenolol": {"qty": 200, "price": 13},
            "Hydrogen Peroxide": {"qty": 110, "price": 95},
            "Epinephrine": {"qty": 37, "price": 15},
            "Betamethasone": {"qty": 0, "price": 22},
            "Domperidone": {"qty": 2, "price": 31},
            "Morphine": {"qty": 0, "price": 17.70},
        }
        self.lab_tests = {
            "X-Ray": 1000,
            "Blood Test (Full Body)": 3500,
            "MRI": 5000,
            "ECG": 200,
            "Stool Tests": 1500,
            "CT scans": 800,
            "Pregnancy Tests": 1000,
            "Urinalysis": 1200,
            "Biopsies": 1000,
            "BRCA": 5000,
            "BCR-ABL1 (Cancer risk Diagonsis)": 10000,
        }
        self.ambulances = [
            {"id": "AMB-1", "status": "Available"},
            {"id": "AMB-2", "status": "Busy"},
            {"id": "AMB-3", "status": "Available"}
        ]

        self.doctors_csv()
        self.patients_csv()

    def log(self, message):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {message}")
        try:
            with open("hospital_logs.txt", "a") as log_file:
                log_file.write(f"[{timestamp}] {message}\n")
        except Exception as e:
            print(f"Error writing log: {e}")

    def save_doctors_csv(self):
        try:
            with open("doctors.csv", "w", newline='') as csvfile:
                field = ['doctor_id', 'name', 'specialization', 'fee']
                writer = csv.DictWriter(csvfile, fieldnames=field)
                
                writer.writeheader()
                for doctor_id, doctor_info in self.doctors.items():
                    writer.writerow({
                        'doctor_id': doctor_id,
                        'name': doctor_info['name'],
                        'specialization': doctor_info['specialization'],
                        'fee': doctor_info['fee']
                    })
            self.log("Doctors data saved to CSV successfully.")
        except Exception as e:
            print(f"Error saving doctors to CSV: {e}")

    def doctors_csv(self):
        try:
            if os.path.exists("doctors.csv"):
                with open("doctors.csv", "r") as csvfile:
                    reader = csv.DictReader(csvfile)
                    load_doctors = {}
                    for row in reader:
                        load_doctors[row['doctor_id']] = {
                            'name': row['name'],
                            'specialization': row['specialization'],
                            'fee': int(row['fee'])
                        }
                    if load_doctors:
                        self.doctors = load_doctors
                        self.log("Doctors data loaded from CSV successfully.")
        except Exception as e:
            print(f"Error loading doctors from CSV: {e}. Using default data.")

    def save_patients_csv(self):
        try:
            with open("patients.csv", "w", newline='') as csvfile:
                field = ['patient_id', 'name', 'age', 'type', 'history', 'bill', 'medicine_prescribed', 'lab_requests']
                writer = csv.DictWriter(csvfile, fieldnames=field)
                
                writer.writeheader()
                for patient_id, patient_info in self.patients.items():
                    writer.writerow({
                        'patient_id': patient_id,
                        'name': patient_info['name'],
                        'age': patient_info['age'],
                        'type': patient_info['type'],
                        'history': '|'.join(patient_info['history']),
                        'bill': patient_info['bill'],
                        'medicine_prescribed': ','.join(patient_info['medicine_prescribed']),
                        'lab_requests': ','.join(patient_info['lab_requests'])
                    })
            self.log("Patients data saved to CSV successfully.")
        except Exception as e:
            print(f"Error saving patients to CSV: {e}")

    def patients_csv(self):
        try:
            if os.path.exists("patients.csv"):
                with open("patients.csv", "r") as csvfile:
                    reader = csv.DictReader(csvfile)
                    for row in reader:
                        self.patients[row['patient_id']] = {
                            'name': row['name'],
                            'age': row['age'],
                            'type': row['type'],
                            'history': row['history'].split('|') if row['history'] else [],
                            'bill': float(row['bill']),
                            'medicine_prescribed': row['medicine_prescribed'].split(',') if row['medicine_prescribed'] else [],
                            'lab_requests': row['lab_requests'].split(',') if row['lab_requests'] else []
                        }
                self.log("Patients data loaded from CSV successfully.")
        except Exception as e:
            print(f"Error loading patients from CSV: {e}. Starting with empty patient list.")

    def admin_menu(self):
        print("\n==== ADMIN PANEL ====")
        print("1. Add New Doctor")
        print("2. View Inventory")
        print("3. View All Doctors")
        print("4. Return to Main Menu")
        choice = input("Enter choice: ").strip()
        
        if choice == '1':
            try:
                name = input("Doctor Name: ").strip()
                if not name:
                    print("Error: Name cannot be empty!")
                    return
                
                specialization = input("Specialization: ").strip()
                if not specialization:
                    print("Error: Specialization cannot be empty!")
                    return
                
                fee = int(input("Consultation Fee: ").strip())
                
                if fee < 0:
                    print("Error: Fee cannot be negative!")
                    return
                
                doctor_id = f"DR{random.randint(1000,9999)}"
                while doctor_id in self.doctors:
                    doctor_id = f"DR{random.randint(1000,9999)}"
                
                self.doctors[doctor_id] = {"name": name, "specialization": specialization, "fee": fee}
                self.save_doctors_csv()
                print(f"Doctor {name} added with ID {doctor_id}")
                self.log(f"New doctor added: {doctor_id} - {name}")
            except ValueError:
                print("Error: Invalid fee amount. Please enter a number.")
                
        elif choice == '2':
            print("\n==== INVENTORY ====")
            for item, details in self.inventory.items():
                qty_display = details['qty'] if isinstance(details['qty'], int) else "Out of Stock"
                print(f"{item}: Qty {qty_display} | ${details['price']}")
                
        elif choice == '3':
            print("\n==== ALL DOCTORS ====")
            for doctor_id, doctor_info in self.doctors.items():
                print(f"{doctor_id}: {doctor_info['name']} | {doctor_info['specialization']} | Fee: ${doctor_info['fee']}")
                
        elif choice == '4':
            return
        else:
            print("Invalid Choice")

    def patient_menu(self):
        print("\n==== RECEPTION DESK ====")
        print("1. Register New Patient (OPD/IPD)")
        print("2. View Patient Details")
        print("3. View All Patients")
        choice = input("Enter choice: ").strip()

        if choice == '1':
            try:
                name = input("Patient Name: ").strip()
                if not name:
                    print("Error: Name cannot be empty!")
                    return
                
                age = input("Age: ").strip()
                if not age.isdigit() or int(age) < 0 or int(age) > 150:
                    print("Error: Please enter a valid age!")
                    return
                
                patient_type = input("Type (OPD/IPD): ").strip().upper()
                if patient_type not in ['OPD', 'IPD']:
                    print("Error: Type must be OPD or IPD!")
                    return
                
                patient_id = f"P{random.randint(1000,9999)}"
                while patient_id in self.patients:
                    patient_id = f"P{random.randint(1000,9999)}"
                
                self.patients[patient_id] = {
                    "name": name, "age": age, "type": patient_type,
                    "history": [], "bill": 0, "medicine_prescribed": [], "lab_requests": []
                }
                self.save_patients_csv()
                print(f"Patient Registered! Unique Patient-ID: {patient_id}")
                self.log(f"Patient {patient_id} registered.")
            except Exception as e:
                print(f"Error registering patient: {e}")
            
        elif choice == '2':
            patient_id = input("Enter Patient ID: ").strip()
            if patient_id in self.patients:
                pat = self.patients[patient_id]
                print(f"\n--- Patient Details ---")
                print(f"ID: {patient_id}")
                print(f"Name: {pat['name']}")
                print(f"Age: {pat['age']}")
                print(f"Type: {pat['type']}")
                print(f"Bill: ${pat['bill']}")
                print(f"History: {pat['history']}")
                print(f"Medicines: {pat['medicine_prescribed']}")
                print(f"Lab Requests: {pat['lab_requests']}")
            else:
                print("Patient not found.")
                
        elif choice == '3':
            if not self.patients:
                print("No patients registered yet.")
            else:
                print("\n--- ALL PATIENTS ---")
                for pat_id, pat_info in self.patients.items():
                    print(f"{pat_id}: {pat_info['name']} | Age: {pat_info['age']} | Type: {pat_info['type']} | Bill: ${pat_info['bill']}")

    def doctor_menu(self):
        print("\n==== DOCTOR DASHBOARD ====")
        doctor_id = input("Enter Doctor ID (e.g., DR1001): ").strip()
        
        if doctor_id not in self.doctors:
            print("Access Denied. Invalid Doctor ID.")
            return

        patient_id = input("Enter Patient ID to Consult: ").strip()
        if patient_id not in self.patients:
            print("Patient not found.")
            return
            
        pat = self.patients[patient_id]
        print(f"Consulting: {pat['name']} | Age: {pat['age']}")

        diagnosis = input("Enter Diagnosis: ").strip()
        if not diagnosis:
            print("Diagnosis cannot be empty!")
            return
            
        pat['history'].append(f"Diagnosis: {diagnosis} by {self.doctors[doctor_id]['name']}")
        pat['bill'] += self.doctors[doctor_id]['fee']
        print(f"Consultation fee ${self.doctors[doctor_id]['fee']} added to bill.")
        self.log(f"Doctor {doctor_id} consulted patient {patient_id}")

        if input("Prescribe Medicine? (y/n): ").strip().lower() == 'y':
            med = input("Enter Medicine Name (from inventory): ").strip()
            if med:
                pat['medicine_prescribed'].append(med)
                print(f"Medicine {med} prescribed.")
        
        if input("Order Lab Test? (y/n): ").strip().lower() == 'y':
            print("Available tests:", ', '.join(self.lab_tests.keys()))
            test = input("Enter Test Name: ").strip()
            if test:
                pat['lab_requests'].append(test)
                print(f"Lab test {test} ordered.")
        
        self.save_patients_csv()

    def pharmacy_menu(self):
        print("\n==== PHARMACY ====")
        patient_id = input("Enter Patient ID: ").strip()
        
        if patient_id not in self.patients:
            print("Patient not found.")
            return
            
        meds = self.patients[patient_id]['medicine_prescribed']
        if not meds:
            print("No prescriptions found.")
            return

        print(f"Prescribed: {meds}")
        for med in meds:
            if med in self.inventory:
                qty = self.inventory[med]['qty']
                if isinstance(qty, int) and qty > 0:
                    cost = self.inventory[med]['price']
                    self.patients[patient_id]['bill'] += cost
                    self.inventory[med]['qty'] -= 1
                    print(f"Dispensed {med}. ${cost} added to bill.")
                    self.log(f"Medicine {med} dispensed to patient {patient_id}")
                else:
                    print(f"{med} is OUT OF STOCK.")
            else:
                print(f"{med} not found in inventory system.")
    
        self.patients[patient_id]['medicine_prescribed'] = []
        self.save_patients_csv()

    def lab_menu(self):
        print("\n==== PATHOLOGY LAB ====")
        patient_id = input("Enter Patient ID: ").strip()
        
        if patient_id not in self.patients:
            print("Patient not found.")
            return
            
        reqs = self.patients[patient_id]['lab_requests']
        if not reqs:
            print("No pending lab requests.")
            return

        for test in reqs:
            if test in self.lab_tests:
                cost = self.lab_tests[test]
                self.patients[patient_id]['bill'] += cost
                print(f"Performing {test}... Result: NORMAL")
                self.patients[patient_id]['history'].append(f"Lab: {test} (Normal)")
                print(f"${cost} added to bill.")
                self.log(f"Lab test {test} performed for patient {patient_id}")
            else:
                print(f"Test {test} unavailable.")
        
        self.patients[patient_id]['lab_requests'] = []
        self.save_patients_csv()

    def billing_menu(self):
        print("\n==== BILLING DEPARTMENT ====")
        patient_id = input("Enter Patient ID: ").strip()
        
        if patient_id not in self.patients:
            print("Patient not found.")
            return
            
        amount = self.patients[patient_id]['bill']
        print(f"Patient: {self.patients[patient_id]['name']}")
        print(f"Total Outstanding Amount: ${amount}")
        
        if amount <= 0:
            print("No outstanding balance.")
            return
        
        pay = input("Process Payment now? (y/n): ").strip()
        if pay.lower() == 'y':
            self.patients[patient_id]['bill'] = 0
            self.save_patients_csv()
            print("Payment Successful. Receipt generated.")
            self.log(f"Payment of ${amount} received from {patient_id}")

    def emergency_menu(self):
        print("\n==== EMERGENCY SERVICES ====")
        print("1. Dispatch Ambulance")
        print("2. Check Blood Bank (Simulation)")
        choice = input("Enter choice: ").strip()
        
        if choice == '1':
            dispatched = False
            for amb in self.ambulances:
                if amb['status'] == "Available":
                    amb['status'] = "Busy"
                    print(f"Ambulance {amb['id']} dispatched immediately!")
                    self.log(f"Ambulance {amb['id']} dispatched")
                    dispatched = True
                    break
            if not dispatched:
                print("All ambulances are busy!")
                
        elif choice == '2':
            print("Blood Stock: A+ (5 units), O- (2 units), B+ (10 units)")
        else:
            print("Invalid Input!")

    def main_menu(self):
        while True:
            try:
                print("\n" + "="*40)
                print(" HOSPITAL MANAGEMENT SYSTEM (HMS) ")
                print("="*40)
                print("1. Admin")
                print("2. Reception (Patient Registration)")
                print("3. Doctor (EHR)")
                print("4. Pharmacy")
                print("5. Lab")
                print("6. Billing")
                print("7. Emergency")
                print("8. Exit")
                
                choice = input("Select Department: ").strip()
                
                if choice == '1': 
                    self.admin_menu()
                elif choice == '2': 
                    self.patient_menu()
                elif choice == '3': 
                    self.doctor_menu()
                elif choice == '4': 
                    self.pharmacy_menu()
                elif choice == '5': 
                    self.lab_menu()
                elif choice == '6': 
                    self.billing_menu()
                elif choice == '7': 
                    self.emergency_menu()
                elif choice == '8': 
                    print("Saving all data...")
                    self.save_doctors_csv()
                    self.save_patients_csv()
                    print("System Shutting Down...")
                    sys.exit()
                else:
                    print("Invalid choice. Please select 1-8.")
            except KeyboardInterrupt:
                print("\n\nReceived interrupt signal. Saving data...")
                self.save_doctors_csv()
                self.save_patients_csv()
                print("System Shutting Down...")
                sys.exit()
            except Exception as e:
                print(f"Error occurred: {e}. Please try again.")

if __name__ == "__main__":
    app = HospitalManager()
    app.main_menu()
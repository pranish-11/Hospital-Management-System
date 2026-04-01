from doctor import Doctor
from patient import Patient

class Admin:
    def __init__(self, username, password, address=""):
        self.username = username
        self.password = password
        self.address = address

    def login(self):
        print("-----Login-----")
        u = input("Enter username: ")
        p = input("Enter password: ")
        return u == self.username and p == self.password

    def find_index(self, index, doctors):
        return 0 <= index < len(doctors)

    def get_doctor_details(self):
        print("-----Register Doctor-----")
        first = input("Enter doctor's first name: ")
        last = input("Enter doctor's surname: ")
        spec = input("Enter doctor's speciality: ")
        return first, last, spec

    def view(self, doctors):
        print("ID  Full Name           Speciality")
        for i, d in enumerate(doctors, start=1):
            print(f"{i:<4}{d.full_name():<20}{d.get_speciality()}")

    def view_patient(self, patients):
        print("-----List of Patients-----")
        print("ID  Full Name           Age  Mobile       Address")
        for i, p in enumerate(patients, start=1):
            print(f"{i:<4}{p.full_name():<20}{p.age:<5}{p.mobile:<13}{p.address:<15}")

    def doctor_management(self, doctors):
        print("-----Doctor Management-----")
        print("1 - Register")
        print("2 - View")
        print("3 - Update")
        print("4 - Delete")
        choice = input("Input: ")

        if choice == "1":
            first, last, spec = self.get_doctor_details()
            new_doc = Doctor(first, last, spec)
            if not any(d.full_name() == new_doc.full_name() for d in doctors):
                doctors.append(new_doc)
                print("Doctor registered.")
            else:
                print("Name already exists.")

        elif choice == "2":
            print("-----List of Doctors-----")
            self.view(doctors)

        elif choice == "3":
            print("-----List of Doctors-----")
            self.view(doctors)
            idx = int(input("Enter doctor ID to update: ")) - 1
            if self.find_index(idx, doctors):
                print("Choose the field to be updated:")
                print("1 First name")
                print("2 Surname")
                print("3 Speciality")
                field = input("Input: ")
                if field == "1":
                    doctors[idx].set_first_name(input("Enter the new first name: "))
                elif field == "2":
                    doctors[idx].set_surname(input("Enter the new surname: "))
                elif field == "3":
                    doctors[idx].set_speciality(input("Enter the new speciality: "))
                print("Doctor updated.")
            else:
                print("Invalid ID.")

        elif choice == "4":
            print("-----Delete Doctor-----")
            self.view(doctors)
            idx = int(input("Enter the ID of the doctor to be deleted: ")) - 1
            if self.find_index(idx, doctors):
                doctors.pop(idx)
                print("Doctor deleted.")
            else:
                print("Invalid ID.")

    def add_patient(self, patients):
        print("----- Add New Patient -----")
        first = input("First name: ")
        last = input("Surname: ")
        age = int(input("Age: "))
        mobile = input("Mobile: ")
        address = input("Address: ")
        symptoms = input("Enter symptoms: ").split(",")
        symptoms = [s.strip() for s in symptoms if s.strip()]
        patients.append(Patient(first, last, age, mobile, address, symptoms))
        print("Patient added successfully.")

    def view_patient_symptoms(self, patients):
        print("----- Patient Symptoms -----")
        print("ID  Full Name           Symptoms")
        for i, p in enumerate(patients, start=1):
            symptoms_text = ", ".join(p.symptoms) if p.symptoms else "No symptoms"
            print(f"{i:<4}{p.full_name():<20}{symptoms_text}")

    def assign_doctor_to_patient(self, patients, doctors):
        print("-----Assign-----")
        print("-----Patients-----")
        print("ID  Full Name           Doctor's Name       Age  Mobile       Address        Symptoms")
        for i, p in enumerate(patients, start=1):
            doctor_name = p.doctor.full_name() if p.doctor else "None"
            symptoms_text = ", ".join(p.symptoms) if p.symptoms else "No symptoms"
            print(f"{i:<4}{p.full_name():<20}{doctor_name:<20}{p.age:<5}{p.mobile:<13}{p.address:<15}{symptoms_text}")
        while True:
            pid = int(input("Enter patient ID: ")) - 1
            if 0 <= pid < len(patients):
                patient = patients[pid]
                break
            else:
                print("Invalid patient ID. Please try again.")
        while True:      
            print("-----Doctors Select-----")
            print("Select a doctor that fits these symptoms:")
            print("ID  Full Name           Speciality")
            for i, d in enumerate(doctors, start=1):
                print(f"{i:<4}{d.full_name():<20}{d.speciality:<15}")

            did = int(input("Enter doctor ID: ")) - 1
            if 0 <= did < len(doctors):
                doctor = doctors[did]
                patient.doctor = doctor
                doctor.add_patient(patient)
                print("Patient is now assigned to Doctor.")
                break
            else:
                print("Invalid doctor ID. Please try again.")
       

    def relocate_patient(self, patients, doctors):
        print("-----Relocate Patient-----")
        self.view_patient(patients)
        pid = int(input("Enter patient ID to relocate: ")) - 1
        if 0 <= pid < len(patients):
            current_doc = patients[pid].get_doctor()
            print(f"Current doctor: {current_doc.full_name() if current_doc else 'None'}")
            print("-----List of Doctors-----")
            self.view(doctors)
            did = int(input("Enter new doctor ID: ")) - 1
            if self.find_index(did, doctors):
                for d in doctors:
                    if patients[pid] in d.patients:
                        d.patients.remove(patients[pid])
                patients[pid].link(doctors[did])
                doctors[did].add_patient(patients[pid])
                print("Patient relocated successfully.")
            else:
                print("Invalid doctor ID.")
        else:
            print("Invalid patient ID.")

    def discharge(self, patients, discharged):
        print("-----View Patients-----")
        print("ID  Full Name           Doctor's Name       Age  Mobile       Address        Symptoms")
        for i, p in enumerate(patients, start=1):
            doctor_name = p.doctor.full_name() if p.doctor else "None"
            symptoms_text = ", ".join(p.symptoms) if p.symptoms else "No symptoms"
            print(f"{i:<4}{p.full_name():<20}{doctor_name:<20}{p.age:<5}{p.mobile:<13}{p.address:<15}{symptoms_text}")

        op = input("Do you want to discharge a patient (Y/N): ").lower()
        if op in ["yes", "y", "Y"]:
            print("-----Discharge Patient-----")
            pid = int(input("Please enter the patient ID: ")) - 1
            if 0 <= pid < len(patients):
                op2 = input("Confirm discharge (Y/N): ").lower()
                if op2 in ["yes", "y","Y"]:
                    discharged_patient = patients.pop(pid)
                    discharged.append(discharged_patient)
                    print("Patient discharged.")
                elif op2 in ["no", "n", "N"]:
                    print("Discharge cancelled.")
                else:
                    print("Please answer by yes or no.")
            else:
                print("Invalid patient ID.")
        elif op in ["no", "n", "N"]:
            return
        else:
            print("Please answer by yes or no.")


    def view_discharge(self, discharged):
        print("-----Discharged Patients-----")
        print("ID  Full Name           Doctor's Name       Age  Mobile       Address        Symptoms")
        for i, p in enumerate(discharged, start=1):
            doctor_name = p.doctor.full_name() if p.doctor else "None"
            symptoms_text = ", ".join(p.symptoms) if p.symptoms else "No symptoms"
            print(f"{i:<4}{p.full_name():<20}{doctor_name:<20}{p.age:<5}{p.mobile:<13}{p.address:<15}{symptoms_text}")

    def update_details(self):
        print("-----Update Admin Details-----")
        self.username = input("New username: ")
        self.password = input("New password: ")
        self.address = input("New address: ")

        with open("admin_details.txt", "w") as file:
            file.write(f"Username: {self.username}\n")
            file.write(f"Password: {self.password}\n")
            file.write(f"Address: {self.address}\n")
        print("Admin details updated.")

    def save_patients(self, patients, filename="patients.txt"):
        with open(filename, "w") as f:
            for p in patients:
                line = f"{p.first_name},{p.surname},{p.age},{p.mobile},{p.address},{';'.join(p.symptoms)}\n"
                f.write(line)
        print("Patients saved to file.")

    def load_patients(self, filename="patients.txt"):
        patients = []
        try:
            with open(filename, "r") as f:
                for line in f:
                    data = line.strip().split(",")
                    if len(data) >= 6:
                        first, last, age, mobile, address, symptoms_str = data
                        symptoms = symptoms_str.split(";") if symptoms_str else []
                        patients.append(Patient(first, last, int(age), mobile, address, symptoms))
            print("Patients loaded from file.")
        except FileNotFoundError:
            print("No patient file found.")
        return patients

    def add_appointment(self, doctors, patients):
        print("-----Appointment Booking-----")
        self.view_patient(patients)
        pid = int(input("Choose patient ID: ")) - 1
        print("-----List of Doctors-----")
        self.view(doctors)
        did = int(input("Choose doctor ID: ")) - 1
        if 0 <= pid < len(patients) and self.find_index(did, doctors):
            date = input("Enter appointment date (YYYY-MM-DD): ")
            doctors[did].add_appointment(patients[pid], date)
            print("Appointment booked.")

    def management_report(self, patients, doctors):
        print("-----Management Report-----")
        print(f"Total doctors: {len(doctors)}")
        print(f"Total patients: {len(patients)}")

        print("\nPatients per Doctor:")
        for d in doctors:
            print(f"- {d.full_name()}: {len(d.patients)} patients")

        print("\nAppointments per Doctor:")
        for d in doctors:
            print(f"- {d.full_name()}:")
            if d.appointments:
                date_counts = {}
                for patient, date in d.appointments:
                    date_counts[date] = date_counts.get(date, 0) + 1
                for date, count in date_counts.items():
                    print(f"  {date}: {count}")
            else:
                print("  No appointments")

        print("\nPatients by illness type:")
        illness_count = {}
        for p in patients:
            for s in p.symptoms:
                illness_count[s] = illness_count.get(s, 0) + 1
        for illness, count in illness_count.items():
            print(f"- {illness}: {count} patients")

    def view_patients_by_family(self, patients):
        print("-----Patients by Family-----")
        families = {}
        for p in patients:
            families.setdefault(p.surname, []).append(p)

        for surname, members in families.items():
            print(f"\nFamily: {surname}")
            for m in members:
                symptoms_text = ", ".join(m.symptoms) if m.symptoms else "No symptoms"
                print(f" {m.full_name():<12} | {m.age:<3} | {m.mobile:<11} | {m.address:<10} | Symptoms: {symptoms_text}")
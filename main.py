from admin import Admin
from doctor import Doctor
from patient import Patient

def main():

    admin = Admin("admin", "123", "Kathmandu")

    doctors = [
        Doctor("John", "Smith", "Internal Med"),
        Doctor("Jone", "Smith", "Pediatrics"),
        Doctor("Jone", "Carlos", "Cardiology")
    ]

    patients = [
        Patient("Sara", "Smith", 20, "07012345678", "Kathmandu", ["Fever"]),
        Patient("Mike", "Jones", 37, "07555551234", "Pokhara", ["Ear infection"]),
        Patient("David", "Smith", 15, "07123456789", "Lalitpur", ["Chest pain"])
    ]

    discharged_patients = []

    while True:
        if admin.login():
            print("Login successful")
            break
        else:
            print("Incorrect username or password")

    while True:
        print("-----Choose an Operation-----")
        print("1 - Register/View/Update/Delete")
        print("2 - View Patients")
        print("3 - Add Patients")
        print("4 - View Patient Symptoms")
        print("5 - Assign Doctor to Patient")
        print("6 - Relocate Patient to Another Doctor")
        print("7 - Discharge Patient")
        print("8 - View Discharged Patients")
        print("9 - Update Admin Details")
        print("10 - View Patients Grouped by Family")
        print("11 - Save Patients to File")
        print("12 - Load Patients from File")
        print("13 - Book Appointment")
        print("14 - Management Report")
        print("15 - Quit")

        op = input("Option: ")

        if op == "1":
            admin.doctor_management(doctors)

        elif op == "2":
            admin.view_patient(patients)

        elif op == "3":
            admin.add_patient(patients)

        elif op == "4":
            admin.view_patient_symptoms(patients)

        elif op == "5":
            admin.assign_doctor_to_patient(patients, doctors)

        elif op == "6":
            admin.relocate_patient(patients, doctors)

        elif op == "7":
            admin.discharge(patients, discharged_patients)

        elif op == "8":
            admin.view_discharge(discharged_patients)

        elif op == "9":
            admin.update_details()

        elif op == "10":
            admin.view_patients_by_family(patients)

        elif op == "11":
            admin.save_patients(patients)

        elif op == "12":
            patients = admin.load_patients()

        elif op == "13":
            admin.add_appointment(doctors, patients)

        elif op == "14":
            admin.management_report(patients, doctors)

        elif op == "15":
            print("Exiting program...")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
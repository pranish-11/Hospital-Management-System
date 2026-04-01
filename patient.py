class Patient:
    def __init__(self, first_name, surname, age, mobile, address, symptoms=None):
        self.first_name = first_name
        self.surname = surname
        self.age = age
        self.mobile = mobile
        self.address = address
        self.doctor = None
        self.symptoms = symptoms if symptoms else []

    def full_name(self):
        return self.first_name + " " + self.surname

    def get_doctor(self):
        return self.doctor

    def link(self, doctor):
        self.doctor = doctor   

    def add_symptom(self, symptom):
        self.symptoms.append(symptom)

    def print_symptoms(self):
        if not self.symptoms:
            print("No symptoms recorded.")
        else:
            for s in self.symptoms:
                print("-", s)

    def __str__(self):
        doctor_name = self.doctor.full_name() if self.doctor else "None"
        symptoms_text = ", ".join(self.symptoms) if self.symptoms else "No symptoms"
        return (
            f"{self.full_name():^20}|{doctor_name:^20}|{self.age:^5}|"
            f"{self.mobile:^12}|{self.address:^15}|Symptoms: {symptoms_text}"
        )

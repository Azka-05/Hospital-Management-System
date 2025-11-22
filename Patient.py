class Patient:

    def __init__(self, first_name, surname, symptoms , age, mobile, postcode):
        self.first_name = first_name
        self.surname = surname
        self.__age = age
        self.__mobile = mobile
        self.__postcode = postcode
        self.__doctor = 'None'
        self.symptoms = symptoms

    def full_name(self):
        """Returns the full name of the patient."""
        return f"{self.first_name} {self.surname}"

    def get_doctor(self):
        """Returns the doctor of the patient."""
        return self.__doctor

    def link(self, doctor):
        """Links the patient with a doctor.
        
        """
        self.__doctor = doctor

    def print_symptoms(self):
        """Prints all the symptoms of the patient."""
        if self.symptoms:
            print("Symptoms:")
            for symptom in self.symptoms:
                print(f"- {symptom}")
        else:
            print("No symptoms recorded.")

    def __str__(self):
        return (f'{self.full_name():^30}| {self.symptoms:^20}|{self.__doctor:^30}|{self.__age:^5}'
                f'|{self.__mobile:^15}|{self.__postcode:^10}')
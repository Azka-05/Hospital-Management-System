class Doctor:

    def __init__(self, first_name, surname, speciality):
        
        self.__first_name = first_name
        self.__surname = surname
        self.__speciality = speciality
        self.__patients = []  # List to store patients
        self.__appointments = []  # List to store appointments

    def full_name(self):
        """Returns the full name of the doctor."""
        return f"{self.__first_name} {self.__surname}"

    def get_first_name(self):
        """Returns the first name of the doctor."""
        return self.__first_name

    def set_first_name(self, new_first_name):
        """Updates the first name of the doctor."""
        self.__first_name = new_first_name

    def get_surname(self):
        """Returns the surname of the doctor."""
        return self.__surname

    def set_surname(self, new_surname):
        """Updates the surname of the doctor."""
        self.__surname = new_surname

    def get_speciality(self):
        """Returns the speciality of the doctor."""
        return self.__speciality

    def set_speciality(self, new_speciality):
        """Updates the speciality of the doctor."""
        self.__speciality = new_speciality

    def add_patient(self, patient):
        """Adds a new patient to the doctor's patient list."""
        self.__patients.append(patient)

    def __str__(self):
        return f'{self.full_name():^30}|{self.__speciality:^15}'

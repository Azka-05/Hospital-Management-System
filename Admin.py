class Admin:

    def __init__(self, username, password, address=''):

        self.__username = username
        self.__password = password
        self.__address = address

    def view(self, a_list):
        for index, item in enumerate(a_list):
            print(f'{index + 1:3}|{item}')

    def login(self):
        print("-----Login-----")
        username = input('Enter the username: ')
        password = input('Enter the password: ')

        if username == self.__username and password == self.__password:
            print("Login successful!")
            return self.__username
        else:
            raise Exception("The username or password is incorrect.")

    def find_index(self, index, doctors):
        """Check that the doctor ID exists."""
        return index in range(len(doctors))

    def get_doctor_details(self):
        """
        Get the details needed to add a doctor.
        """
        first_name = input("Enter the doctor's first name: ")
        surname = input("Enter the doctor's surname: ")
        speciality = input("Enter the doctor's speciality: ")
        return first_name, surname, speciality

    def doctor_management(self, doctors):
        """
        Manage registering, viewing, updating, and deleting doctors.

        """
        print("-----Doctor Management-----")
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')
        op = input('Input: ')

        if op == '1':  # Register
            print("-----Register-----")
            first_name, surname, speciality = self.get_doctor_details()
            name_exists = any(
                doctor.get_first_name() == first_name and doctor.get_surname() == surname for doctor in doctors)
            if name_exists:
                print('Name already exists.')
                return
            doctors.append(Doctor(first_name, surname, speciality))
            print('Doctor registered.')

        elif op == '2':  # View
            print("-----List of Doctors-----")
            self.view(doctors)

        elif op == '3':  # Update
            print("-----Update Doctors Details-----")
            print('ID |          Full name           |  Speciality')
            self.view(doctors)
            try:
                index = int(input('Enter the ID of the doctor: ')) - 1
                if self.find_index(index, doctors):
                    doctor = doctors[index]
                    print('Choose the field to be updated:')
                    print(' 1 First name')
                    print(' 2 Surname')
                    print(' 3 Speciality')
                    op = int(input('Input: '))
                    if op == 1:
                        doctor.set_first_name(input('Enter the new first name: '))
                    elif op == 2:
                        doctor.set_surname(input('Enter the new surname: '))
                    elif op == 3:
                        doctor.set_speciality(input('Enter the new speciality: '))
                    else:
                        print("Invalid option.")
                else:
                    print("Doctor not found.")
            except ValueError:
                print("The ID entered is incorrect.")

        elif op == '4':  # Delete
            print("-----Delete Doctor-----")
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)
            try:
                index = int(input('Enter the ID of the doctor to be deleted: ')) - 1
                if self.find_index(index, doctors):
                    doctors.pop(index)
                    print("Doctor deleted successfully.")
                else:
                    print("Doctor not found.")
            except ValueError:
                print("The ID entered is incorrect.")

        else:
            print('Invalid operation chosen. Check your spelling!')

    def view_patient(self, patients):
    
        print("-----View Patients-----")
        print('ID |          Full Name           |      Symptoms      |      Doctors Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)

    def assign_doctor_to_patient(self, patients, doctors):
        """
        Allow the admin to assign a doctor to a patient.
        """
        print("-----Assign-----")
        print("-----Patients-----")
        print('ID |          Full Name           |       Symptoms      |      Doctors Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)

        try:
            patient_index = int(input('Enter the patient ID: ')) - 1
            if not self.find_index(patient_index, patients):
                print('Patient not found.')
                return
        except ValueError:
            print('The ID entered is incorrect.')
            return

        print("-----Doctors-----")
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        try:
            doctor_index = int(input('Enter the doctor ID: ')) - 1
            if self.find_index(doctor_index, doctors):
                patients[patient_index].link(doctors[doctor_index].full_name())
                doctors[doctor_index].add_patient(patients[patient_index])
                print("Doctor assigned successfully.")
            else:
                print("Doctor not found.")
        except ValueError:
            print('The ID entered is incorrect.')

    def discharge(self, patients, discharged_patients):
        """
        Discharge a patient.
    
        """
        print("-----Discharge Patient-----")
        try:
            index = int(input('Enter the patient ID: ')) - 1
            if self.find_index(index, patients):
                discharged_patients.append(patients.pop(index))
                print("Patient discharged successfully.")
            else:
                print("Patient not found.")
        except ValueError:
            print('The ID entered is incorrect.')

    def view_discharge(self, discharged_patients):
        """
        View discharged patients.
       
        """
        print("-----Discharged Patients-----")
        print('ID |          Full Name           |      Doctors Full Name      | Age |    Mobile     | Postcode ')
        self.view(discharged_patients)

    def update_details(self):
        """
        Update the admin's username, password, or address.
        """
        print('Choose the field to be updated:')
        print(' 1 Username')
        print(' 2 Password')
        print(' 3 Address')
        op = int(input('Input: '))
        if op == 1:
            self.__username = input('Enter the new username: ')
        elif op == 2:
            password = input('Enter the new password: ')
            if password == input('Enter the new password again: '):
                self.__password = password
        elif op == 3:
            self.__address = input('Enter the new address: ')
        else:
            print("Invalid option.")
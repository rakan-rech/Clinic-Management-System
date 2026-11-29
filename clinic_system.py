from patinent import Patient
from linked_list import Linkedlist
from clinic_queue import Queue
from stack import Stack

class ClinicSystem:
    def __init__(self):
        self.patients = Linkedlist()
        self.waiting_queue = Queue()
        self.history = Stack()

#    تسجيل مريض جديد واضافته الى سجل المرضى وطابور الانتاظر
    def register_patient(self,patient_id,name,age,comp):
        patient = Patient(patient_id,name,age,comp)
        self.patients.add_patinent(patient) 
        self.waiting_queue.enqueue(patient)

        print("Patient registered successfull!")

    def serve_next_patient(self):
        patient = self.waiting_queue.dequeue()

        if patient is None:
            print("No patient in Waiting queue! ")
            return
        self.history.push(patient)
        print("\n Patient is now being served:")
        patient.display_info()

    def undo_last_server(self):
        patient = self.history.pop()
        if patient is None:
            print("No patient history undo!")
            return
        self.waiting_queue.queue_front(patient)

        print("\n--- successful!")
        patient.display_info()    

    def search_patient(self,patient_id):
        patient = self.patients.serch_patinent(patient_id)
        if patient is None:
            print("patient not found!!")
            return

        print("\n Patient found successfully :") 
        patient.display_info()


    def delete_patient(self,patient_id):
        deleted = self.patients.delete_patinent(patient_id)

        if deleted:
            self.waiting_queue.remove_patient(patient_id)
            self.history.remove_patient(patient_id)
            print("Patient deleted successfully!") 

        else:
            print("Patient not found!")  

    def display_service_history(self):
        print("\n--- Service History  ---") 
        self.history.display_stack()


    def display_all_patients(self):
        print("\n--- All Registered Patient ---")
        self.patients.display_patinent()
        print("------------------------------------------")

    def display_waiting_queue(self):
        print("\n--- Waiting Queue ---")
        self.waiting_queue.display_queue()
        print("------------------------------------------")
        




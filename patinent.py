class Patient:
    def __init__(self,patient_id,name,age,comp):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.comp = comp

    def display_info(self):
        print(f"patient_id : {self.patient_id}")    
        print(f"Name : {self.name}")    
        print(f"Age : {self.age}")    
        print(f"complaint : {self.comp}")  
        print('-------------------------------------------------------------------------------')

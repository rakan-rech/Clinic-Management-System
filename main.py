from os import name

from clinic_system import ClinicSystem

clinic = ClinicSystem()

# تشغيل القائمة الرئيسية للنظام
while True:

    print("\n========== Clinic Management System ==========")
    print("1. Register New Patient")
    print("2. Search for Patient")
    print("3. Delete Patient")
    print("4. Serve Next Patient")
    print("5. Undo Last Service")
    print("6. Display All Patients")
    print("7. Display Waiting Queue")
    print("8. Display Service History")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "0":
        print("Thank you for using our system!")
        break

    elif choice == "1":
        print("\n Register New Patient")
        patient_id = int(input("Enter Patient_ID :"))
        name = input("Enter Patient Nmae :")
        age = int(input("Enter Patient Age :"))
        complaint = input(" Enter Patient Complaint :")
        clinic.register_patient(patient_id,name,age,complaint)

    elif choice == "2":
        print("\n--- Search for Patient ---")
        patient_id = int(input("Enter Patient_ID :"))
        clinic.search_patient(patient_id)

    elif choice == "3":
        print("\n--- Delete Patient ---")
        patient_id = int(input("Enter Patient_ID :"))
        clinic.delete_patient(patient_id)

    elif choice == "4":
         print("\n--- Serve Next Patient ---") 
         clinic.serve_next_patient()   

    elif choice == "5":
        print("\n--- Undo Last Service ---")
        clinic.undo_last_server()   

    elif choice == "6":
        print("\n--- Display All Patients ---")
        clinic.display_all_patients()

    elif choice == "7":
        print("\n--- Display Waiting Queue ---")
        clinic.display_waiting_queue()

    elif choice == "8":  
        print("\n-- Display Service History ---")  
        clinic.display_service_history()

    else:
        print("This option is not connected yet.")
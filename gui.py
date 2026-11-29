import tkinter as tk
from tkinter import messagebox
from contextlib import redirect_stdout
import io

from clinic_system import ClinicSystem

# إنشاء كائن نظام العيادة
clinic = ClinicSystem()


# إنشاء النافذة الرئيسية
root = tk.Tk()
root.title("Clinic Management System")
root.geometry("1000x650")
root.configure(bg="#f2f5f9")
root.minsize(850, 550)


# عنوان النظام
header = tk.Label(
    root,
    text="Clinic Management System",
    font=("Arial", 23, "bold"),
    bg="#f2f5f9",
    fg="#243447"
)
header.pack(pady=20)


# إنشاء إطار يحتوي القائمة ومساحة العمل
body = tk.Frame(root, bg="#f2f5f9")
body.pack(fill="both", expand=True, padx=15, pady=10)


# إنشاء القائمة الجانبية
sidebar = tk.Frame(body, bg="#243447", width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)


# عنوان القائمة
menu_title = tk.Label(
    sidebar,
    text="MAIN MENU",
    font=("Arial", 16, "bold"),
    bg="#243447",
    fg="white"
)
menu_title.pack(pady=25)


# إنشاء مساحة العمل الرئيسية
main_area = tk.Frame(body, bg="white")
main_area.pack(side="right", fill="both", expand=True)


# وظيفة عرض نتائج العمليات داخل الواجهة
def show_output(output):

    result_box = tk.Text(
        main_area,
        width=60,
        height=15,
        font=("Arial", 11),
        bg="#f7f9fc",
        fg="#243447",
        wrap="word"
    )

    result_box.pack(padx=30, pady=20, fill="both", expand=True)

    result_box.insert("end", output)
    result_box.config(state="disabled")


# وظيفة تنفيذ عملية والتقاط النتائج المطبوعة
def execute_action(action):

    output = io.StringIO()

    with redirect_stdout(output):
        action()

    result = output.getvalue()

    show_output(result)


# وظيفة حذف محتويات الصفحة الحالية
def clear_page():

    for widget in main_area.winfo_children():
        widget.destroy()


# وظيفة إنشاء عنوان القسم
def create_page_title(page_name):

    title = tk.Label(
        main_area,
        text=page_name,
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#243447"
    )
    title.pack(pady=25)


# وظيفة إنشاء حقل إدخال
def create_entry(label_text):

    label = tk.Label(
        main_area,
        text=label_text,
        font=("Arial", 11),
        bg="white",
        fg="#243447"
    )
    label.pack(pady=5)

    entry = tk.Entry(
        main_area,
        width=35,
        font=("Arial", 11)
    )
    entry.pack(pady=5)

    return entry


# وظيفة إنشاء زر
def create_button(parent, text, command):

    button = tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 10, "bold"),
        bg="#243447",
        fg="white",
        activebackground="#34495e",
        activeforeground="white",
        relief="flat",
        width=22,
        pady=7
    )
    button.pack(pady=12)


# وظيفة عرض صفحة تسجيل مريض
def register_page():

    clear_page()
    create_page_title("Register New Patient")

    patient_id_entry = create_entry("Patient ID")
    name_entry = create_entry("Patient Name")
    age_entry = create_entry("Patient Age")
    complaint_entry = create_entry("Patient Complaint")

    # وظيفة حفظ بيانات المريض
    def save_patient():

        try:
            patient_id = int(patient_id_entry.get())
            name = name_entry.get().strip()
            age = int(age_entry.get())
            complaint = complaint_entry.get().strip()

            if not name or not complaint:
                messagebox.showwarning(
                    "Warning",
                    "Please fill in all fields!"
                )
                return

            if patient_id <= 0 or age <= 0:
                messagebox.showwarning(
                    "Warning",
                    "ID and Age must be positive numbers!"
                )
                return

            execute_action(
                lambda: clinic.register_patient(
                    patient_id, name, age, complaint
                )
            )

            messagebox.showinfo(
                "Success",
                "Patient registered successfully!"
            )

        except ValueError:
            messagebox.showerror(
                "Error",
                "ID and Age must be numbers!"
            )

    create_button(main_area, "Register Patient", save_patient)


# وظيفة عرض صفحة البحث عن مريض
def search_page():

    clear_page()
    create_page_title("Search Patient")

    patient_id_entry = create_entry("Enter Patient ID")

    # وظيفة البحث عن المريض
    def search():

        try:
            patient_id = int(patient_id_entry.get())

            execute_action(
                lambda: clinic.search_patient(patient_id)
            )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Patient ID!"
            )

    create_button(main_area, "Search Patient", search)


# وظيفة عرض صفحة حذف مريض
def delete_page():

    clear_page()
    create_page_title("Delete Patient")

    patient_id_entry = create_entry("Enter Patient ID")

    # وظيفة حذف المريض
    def delete():

        try:
            patient_id = int(patient_id_entry.get())

            confirm = messagebox.askyesno(
                "Confirm",
                "Are you sure you want to delete this patient?"
            )

            if confirm:
                execute_action(
                    lambda: clinic.delete_patient(patient_id)
                )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Patient ID!"
            )

    create_button(main_area, "Delete Patient", delete)


# وظيفة عرض صفحة استقبال المريض التالي
def serve_page():

    clear_page()
    create_page_title("Serve Next Patient")

    create_button(
        main_area,
        "Serve Next Patient",
        lambda: execute_action(clinic.serve_next_patient)
    )


# وظيفة عرض صفحة التراجع عن آخر استقبال
def undo_page():

    clear_page()
    create_page_title("Undo Last Service")

    create_button(
        main_area,
        "Undo Last Service",
        lambda: execute_action(clinic.undo_last_service)
    )


# وظيفة عرض جميع المرضى
def display_patients_page():

    clear_page()
    create_page_title("All Registered Patients")

    create_button(
        main_area,
        "Display All Patients",
        lambda: execute_action(clinic.display_all_patients)
    )


# وظيفة عرض طابور الانتظار
def waiting_queue_page():

    clear_page()
    create_page_title("Waiting Queue")

    create_button(
        main_area,
        "Display Waiting Queue",
        lambda: execute_action(clinic.display_waiting_queue)
    )


# وظيفة عرض سجل العمليات
def history_page():

    clear_page()
    create_page_title("Service History")

    create_button(
        main_area,
        "Display Service History",
        lambda: execute_action(clinic.display_service_history)
    )


# قائمة أقسام النظام ووظائفها
menu_items = [
    ("Register Patient", register_page),
    ("Search Patient", search_page),
    ("Delete Patient", delete_page),
    ("Serve Next Patient", serve_page),
    ("Undo Last Service", undo_page),
    ("Display All Patients", display_patients_page),
    ("Waiting Queue", waiting_queue_page),
    ("Service History", history_page)
]


# إنشاء أزرار القائمة الجانبية
for item_name, page_function in menu_items:

    button = tk.Button(
        sidebar,
        text=item_name,
        command=page_function,
        font=("Arial", 10),
        bg="#243447",
        fg="white",
        activebackground="#34495e",
        activeforeground="white",
        relief="flat",
        anchor="w",
        padx=15
    )

    button.pack(fill="x", pady=5, padx=8)


# رسالة الترحيب الأولى
welcome = tk.Label(
    main_area,
    text="Welcome to Clinic Management System",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#243447"
)
welcome.pack(pady=80)


# تشغيل الواجهة
root.mainloop()
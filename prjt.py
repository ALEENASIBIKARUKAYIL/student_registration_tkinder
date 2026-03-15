import tkinter as tk
from tkinter import messagebox

# Function to display entered details
def submit_form():
    name = entry_name.get()
    age = entry_age.get()
    gender = gender_var.get()
    course = entry_course.get()

    info = f"Name: {name}\nAge: {age}\nGender: {gender}\nCourse: {course}"
    messagebox.showinfo("Student Details", info)

# Create main window
root = tk.Tk()
root.title("Student Registration Form")
root.geometry("400x350")

# Title label
title = tk.Label(root, text="Student Registration Form", font=("Arial", 16))
title.pack(pady=10)

# Name
label_name = tk.Label(root, text="Name")
label_name.pack()
entry_name = tk.Entry(root)
entry_name.pack()

# Age
label_age = tk.Label(root, text="Age")
label_age.pack()
entry_age = tk.Entry(root)
entry_age.pack()

# Gender
label_gender = tk.Label(root, text="Gender")
label_gender.pack()

gender_var = tk.StringVar()

radio_male = tk.Radiobutton(root, text="Male", variable=gender_var, value="Male")
radio_female = tk.Radiobutton(root, text="Female", variable=gender_var, value="Female")

radio_male.pack()
radio_female.pack()

# Course
label_course = tk.Label(root, text="Course")
label_course.pack()
entry_course = tk.Entry(root)
entry_course.pack()

# Submit Button
submit_btn = tk.Button(root, text="Submit", command=submit_form)
submit_btn.pack(pady=10)

# Run the application
root.mainloop()

import tkinter as tk
from tkinter import filedialog, messagebox

def save_resume():
    name = entry_name.get()
    email = entry_email.get()
    phone = entry_phone.get()
    skills = text_skills.get("1.0", tk.END).strip()
    education = text_education.get("1.0", tk.END).strip()
    experience = text_experience.get("1.0", tk.END).strip()

    resume = f"""
==============================
          RESUME
==============================

Name: {name}
Email: {email}
Phone: {phone}

SKILLS
------
{skills}

EDUCATION
---------
{education}

EXPERIENCE
----------
{experience}
"""

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(resume)
        messagebox.showinfo("Success", "Resume saved successfully!")

root = tk.Tk()
root.title("Resume Builder App")
root.geometry("700x700")

tk.Label(root, text="Name").pack()
entry_name = tk.Entry(root, width=60)
entry_name.pack()

tk.Label(root, text="Email").pack()
entry_email = tk.Entry(root, width=60)
entry_email.pack()

tk.Label(root, text="Phone").pack()
entry_phone = tk.Entry(root, width=60)
entry_phone.pack()

tk.Label(root, text="Skills").pack()
text_skills = tk.Text(root, height=5, width=60)
text_skills.pack()

tk.Label(root, text="Education").pack()
text_education = tk.Text(root, height=5, width=60)
text_education.pack()

tk.Label(root, text="Experience").pack()
text_experience = tk.Text(root, height=8, width=60)
text_experience.pack()

tk.Button(root, text="Save Resume", command=save_resume).pack(pady=10)

root.mainloop()

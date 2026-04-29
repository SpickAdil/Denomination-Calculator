import tkinter as tk
from tkinter import messagebox


def calculate_notes():
    try:
        amount = int(entry.get())

        if amount < 0:
            messagebox.showerror("Error", "Enter a positive amount!")
            return

        notes_2000 = amount // 2000
        amount %= 2000

        notes_500 = amount // 500
        amount %= 500

        notes_100 = amount // 100
        amount %= 100

        result_label.config(
            text=f"2000 Notes: {notes_2000}\n"
            f"500 Notes: {notes_500}\n"
            f"100 Notes: {notes_100}\n"
            f"Remaining Amount: {amount}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")


root = tk.Tk()
root.title("Denominator Calculator")
root.geometry("350x300")


title_label = tk.Label(root, text="Denominator Calculator",
                       font=("Arial", 16, "bold"))
title_label.pack(pady=10)


input_label = tk.Label(root, text="Enter Amount:")
input_label.pack()

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)


calc_button = tk.Button(root, text="Calculate",
                        command=calculate_notes, bg="lightblue")
calc_button.pack(pady=10)


result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=10)


root.mainloop()

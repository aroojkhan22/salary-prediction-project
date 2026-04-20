import tkinter as tk
from tkinter import messagebox
import pandas as pd
import joblib

# Load trained model
model = joblib.load("salary_model.pkl")

# ---------------- FUNCTIONS ----------------
def predict_salary():
    try:
        years = float(entry_years.get())

        input_df = pd.DataFrame({"YearsExperience": [years]})
        prediction = model.predict(input_df)[0]

        result_label.config(
            text=f"💸 Predicted Salary: {prediction:,.2f}",
            fg="#22c55e"
        )

    except:
        messagebox.showerror("Error ❌", "Enter valid number")

def reset_fields():
    entry_years.delete(0, tk.END)
    result_label.config(
        text="✨ Salary Result Will Appear Here ✨",
        fg="white"
    )

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("💼 Salary Prediction AI")
root.geometry("760x560")
root.configure(bg="#050b1f")
root.resizable(False, False)

# Main Card
card = tk.Frame(root, bg="#09142d", bd=0)
card.place(relx=0.5, rely=0.5, anchor="center", width=650, height=460)

# Title
title = tk.Label(
    card,
    text="💼 Salary Prediction",
    font=("Arial", 30, "bold"),
    bg="#09142d",
    fg="white"
)
title.pack(pady=(25,10))

# Subtitle
sub = tk.Label(
    card,
    text="📈 Enter Years of Experience",
    font=("Arial", 16),
    bg="#09142d",
    fg="#d1d5db"
)
sub.pack(pady=(0,18))

# Entry
entry_years = tk.Entry(
    card,
    font=("Arial", 20),
    justify="center",
    bd=0,
    bg="#1e293b",
    fg="white",
    insertbackground="white"
)
entry_years.pack(ipady=14, ipadx=120)

# Buttons Frame
btn_frame = tk.Frame(card, bg="#09142d")
btn_frame.pack(pady=25)

# Predict Button
predict_btn = tk.Button(
    btn_frame,
    text="🚀 Predict Salary",
    font=("Arial", 14, "bold"),
    bg="#ff4d6d",
    fg="white",
    activebackground="#9333ea",
    activeforeground="white",
    bd=0,
    padx=25,
    pady=14,
    cursor="hand2",
    command=predict_salary
)
predict_btn.grid(row=0, column=0, padx=12)

# Reset Button
reset_btn = tk.Button(
    btn_frame,
    text="🔄 Reset",
    font=("Arial", 14, "bold"),
    bg="#374151",
    fg="white",
    activebackground="#4b5563",
    activeforeground="white",
    bd=0,
    padx=30,
    pady=14,
    cursor="hand2",
    command=reset_fields
)
reset_btn.grid(row=0, column=1, padx=12)

# Result Box
result_frame = tk.Frame(
    card,
    bg="#0f172a",
    highlightbackground="#9333ea",
    highlightthickness=2
)
result_frame.pack(pady=30, padx=30, fill="x")

result_label = tk.Label(
    result_frame,
    text="✨ Salary Result Will Appear Here ✨",
    font=("Arial", 18, "bold"),
    bg="#0f172a",
    fg="white",
    pady=18
)
result_label.pack()

# Footer
footer = tk.Label(
    card,
    text="🤖 Powered by Machine Learning",
    font=("Arial", 11),
    bg="#09142d",
    fg="#9ca3af"
)
footer.pack(pady=10)

# Run
root.mainloop()
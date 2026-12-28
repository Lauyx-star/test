import tkinter as tk

# 1st step: Define input function

studentname = []
studentmarks = []

def add_student():
    name = entry_name.get()
    if name == "":
        return
    try:
        mark = float(entry_mark.get())
    except ValueError:
        return

    studentname.append(name)
    studentmarks.append(mark)

    # 清空输入框，方便输入下一位
    entry_name.delete(0, tk.END)
    entry_mark.delete(0, tk.END)

    results()

# 2nd step: Define function to calculate results

def results():
    if not studentmarks:
        return

    # 清空旧内容，避免 Label 重复叠加
    for widget in results_frame.winfo_children():
        widget.destroy()

    # 表头
    tk.Label(results_frame, text="Student Name", font=("Arial", 11, "bold"), width=12).grid(row=0, column=0, padx=5, pady=2)
    tk.Label(results_frame, text="Student Mark", font=("Arial", 11, "bold"), width=12).grid(row=0, column=1, padx=5, pady=2)
    tk.Label(results_frame, text="Grade", font=("Arial", 11, "bold"), width=12).grid(row=0, column=2, padx=5, pady=2)

    i = 0
    while i < len(studentname):
        mark = studentmarks[i]

        if mark >= 80:
            grade = "HD"
        elif mark >= 70:
            grade = "D"
        elif mark >= 60:
            grade = "B"
        elif mark >= 50:
            grade = "P"
        else:
            grade = "Fail"

        tk.Label(results_frame, text=studentname[i], font=("Arial", 11), width=12).grid(row=i+1, column=0, padx=5, pady=2)
        tk.Label(results_frame, text=mark, font=("Arial", 11), width=12).grid(row=i+1, column=1, padx=5, pady=2)
        tk.Label(results_frame, text=grade, font=("Arial", 11), width=12).grid(row=i+1, column=2, padx=5, pady=2)

        i += 1

    total = sum(studentmarks)
    average = total / len(studentmarks)

    tk.Label(results_frame, text=f"Total: {total}", font=("Arial", 11, "bold"), width=12).grid(row=i+1, column=0, columnspan=2, padx=5, pady=2)
    tk.Label(results_frame, text=f"Average: {average:.2f}", font=("Arial", 11, "bold"), width=16).grid(row=i+1, column=2, padx=5, pady=2)

# window setup

window = tk.Tk()
window.title("Exercise 6")
window.geometry("480x560")

tk.Label(window, text="~~Excellent Tuition Center~~", font=("Arial", 16, "bold")).pack(pady=15)

# Input setup
tk.Label(window, text="Student Name:", font=("Arial", 12)).pack()
entry_name = tk.Entry(window, width=25, font=("Arial", 12))
entry_name.pack(pady=5)

tk.Label(window, text="Student Mark:", font=("Arial", 12)).pack()
entry_mark = tk.Entry(window, width=25, font=("Arial", 12))
entry_mark.pack(pady=5)

# Button setup
tk.Button(window, text="Add Student", font=("Arial", 12), command=add_student, width=23).pack(pady=25)

# Container frame setup
results_frame = tk.Frame(window)
results_frame.pack(pady=10)

window.mainloop()

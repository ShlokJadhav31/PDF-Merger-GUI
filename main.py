import tkinter as tk
from tkinter import filedialog, messagebox 
from pypdf import PdfWriter  
import os

# ---------- App Functions ----------

def select_pdfs():
    files = filedialog.askopenfilenames(
        title="Select PDF files",
        filetypes=[("PDF Files", "*.pdf")]
    )
    if files:
        pdf_listbox.delete(0, tk.END)
        for file in files:
            pdf_listbox.insert(tk.END, file)


def merge_pdfs():
    if pdf_listbox.size() == 0:
        messagebox.showwarning("No Files", "Please select PDF files to merge.")
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")],
        title="Save merged PDF as"
    )

    if not save_path:
        return

    merger = PdfWriter()

    try:
        for i in range(pdf_listbox.size()):
            merger.append(pdf_listbox.get(i))

        merger.write(save_path)
        merger.close()

        messagebox.showinfo(
            "Success",
            f"PDFs merged successfully!\n\nSaved at:\n{os.path.basename(save_path)}"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------- GUI Setup ----------

root = tk.Tk()
root.title("PDF Merger")
root.geometry("520x420")
root.configure(bg="#f4f6f8")
root.resizable(False, False)

# ---------- Title ----------
title_label = tk.Label(
    root,
    text="PDF Merger Tool",
    font=("Segoe UI", 20, "bold"),
    bg="#f4f6f8",
    fg="#333"
)
title_label.pack(pady=15)

# ---------- Buttons ----------
btn_frame = tk.Frame(root, bg="#f4f6f8")
btn_frame.pack(pady=10)

select_btn = tk.Button(
    btn_frame,
    text="Select PDFs",
    width=15,
    font=("Segoe UI", 11),
    bg="#4CAF50",
    fg="white",
    relief="flat",
    command=select_pdfs
)
select_btn.grid(row=0, column=0, padx=10)

merge_btn = tk.Button(
    btn_frame,
    text="Merge PDFs",
    width=15,
    font=("Segoe UI", 11),
    bg="#2196F3",
    fg="white",
    relief="flat",
    command=merge_pdfs
)
merge_btn.grid(row=0, column=1, padx=10)

# ---------- Listbox ----------
list_frame = tk.Frame(root, bg="#f4f6f8")
list_frame.pack(pady=15)

pdf_listbox = tk.Listbox(
    list_frame,
    width=70,
    height=12,
    font=("Segoe UI", 9),
    selectbackground="#2196F3"
)
pdf_listbox.pack(side=tk.LEFT)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

pdf_listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=pdf_listbox.yview)

# ---------- Footer ----------
footer = tk.Label(
    root,
    text="Select PDFs → Merge → Done",
    bg="#f4f6f8",
    fg="#666",
    font=("Segoe UI", 9)
)
footer.pack(pady=10)

root.mainloop()

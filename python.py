# xlsx_to_csv_gui.py
import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox
import os

def select_excel_file():
    file_path = filedialog.askopenfilename(
        title="Chọn file Excel",
        filetypes=[("Excel files", "*.xlsx *.xls"), ("All files", "*.*")]
    )
    if file_path:
        entry_file.delete(0, tk.END)
        entry_file.insert(0, file_path)

def select_output_folder():
    folder_path = filedialog.askdirectory(title="Chọn thư mục lưu file CSV")
    if folder_path:
        entry_folder.delete(0, tk.END)
        entry_folder.insert(0, folder_path)

def convert_file():
    input_file = entry_file.get().strip()
    output_folder = entry_folder.get().strip()

    if not input_file:
        messagebox.showwarning("Thiếu thông tin", "Vui lòng chọn file Excel!")
        return

    if not os.path.isfile(input_file):
        messagebox.showerror("Lỗi", "File Excel không tồn tại!")
        return

    # Tự động tạo tên file output nếu chưa chọn thư mục
    if not output_folder:
        output_folder = os.path.dirname(input_file)
    
    base_name = os.path.splitext(os.path.basename(input_file))[0]
    output_file = os.path.join(output_folder, base_name + ".csv")

    try:
        df = pd.read_excel(input_file, engine='openpyxl')
        df.to_csv(output_file, index=False, encoding='utf-8-sig')
        messagebox.showinfo("Thành công", f"Đã chuyển xong!\n\n{output_file}")
    except Exception as ex:
        messagebox.showerror("Lỗi", f"Không thể chuyển file.\n\nChi tiết lỗi:\n{str(ex)}")

# ------------------ Giao diện ------------------
root = tk.Tk()
root.title("Chuyển XLSX → CSV")
root.geometry("580x220")
root.resizable(False, False)

# Frame chính
main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill=tk.BOTH, expand=True)

# File Excel
tk.Label(main_frame, text="File Excel:").grid(row=0, column=0, sticky="w", pady=8)
entry_file = tk.Entry(main_frame, width=60)
entry_file.grid(row=0, column=1, padx=8)
tk.Button(main_frame, text="Chọn file", command=select_excel_file).grid(row=0, column=2)

# Thư mục lưu
tk.Label(main_frame, text="Thư mục lưu CSV:").grid(row=1, column=0, sticky="w", pady=8)
entry_folder = tk.Entry(main_frame, width=60)
entry_folder.grid(row=1, column=1, padx=8)
tk.Button(main_frame, text="Chọn thư mục", command=select_output_folder).grid(row=1, column=2)

# Gợi ý: nếu không chọn thư mục → lưu cùng chỗ với file gốc
tk.Label(main_frame, text="(Để trống sẽ lưu cùng thư mục với file gốc)", fg="gray", font=("Arial", 9)).grid(
    row=2, column=1, sticky="w", pady=(0,12))

# Nút Convert
tk.Button(main_frame, text="CHUYỂN FILE", font=("Arial", 12, "bold"),
          bg="#4CAF50", fg="white", padx=20, pady=10,
          command=convert_file).grid(row=3, column=0, columnspan=3, pady=20)

root.mainloop()
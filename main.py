
import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox


# -----------------------------
#       أنواع الملفات
# -----------------------------
FILE_TYPES = {
    "الصور": [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg"],
    "الفيديو": [".mp4", ".mkv", ".avi", ".mov"],
    "المستندات": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "البرامج": [".exe", ".msi"],
    "المضغوط": [".zip", ".rar", ".7z"],
    "الموسيقى": [".mp3", ".wav", ".ogg"],
}


# -----------------------------
#      دالة تحديد نوع الملف
# -----------------------------
def get_file_category(filename):
    ext = os.path.splitext(filename)[1].lower()

    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category

    return "اخرى"


# -----------------------------
#      دالة تنظيم الملفات
# -----------------------------
def organize_files(folder_path):
    log_path = os.path.join(folder_path, "log.txt")

    with open(log_path, "a", encoding="utf-8") as log:
        for item in os.listdir(folder_path):
            item_path = os.path.join(folder_path, item)

            if os.path.isfile(item_path) and item != "log.txt":
                category = get_file_category(item)

                new_folder = os.path.join(folder_path, category)
                os.makedirs(new_folder, exist_ok=True)

                new_path = os.path.join(new_folder, item)

                # لو الملف موجود → نغير الاسم تلقائيًا
                counter = 1
                base, ext = os.path.splitext(item)
                while os.path.exists(new_path):
                    new_filename = f"{base}_{counter}{ext}"
                    new_path = os.path.join(new_folder, new_filename)
                    counter += 1

                shutil.move(item_path, new_path)
                log.write(f"تم نقل: {item} → {category}\n")

    return True


# -----------------------------
#           الواجهة
# -----------------------------
def choose_folder():
    folder = filedialog.askdirectory()
    folder_var.set(folder)


def start_organizing():
    folder = folder_var.get()

    if not folder:
        messagebox.showwarning("تنبيه", "من فضلك اختر فولدر أولا")
        return

    organize_files(folder)
    messagebox.showinfo("تم بنجاح", "تم تنظيم الملفات بنجاح!")


# -----------------------------
#        نافذة البرنامج
# -----------------------------
window = tk.Tk()
window.title("منظّم الملفات")
window.geometry("450x300")
window.config(bg="#e8f0fe")  # خلفية زرقاء فاتحة

# -----------------------------
#          العنوان
# -----------------------------
title = tk.Label(
    window,
    text="برنامج تنظيم الملفات",
    font=("Arial", 20, "bold"),
    bg="#e8f0fe",
    fg="#0d47a1",
)
title.pack(pady=10)

# -----------------------------
#      زر اختيار الفولدر
# -----------------------------
folder_var = tk.StringVar()

choose_btn = tk.Button(
    window,
    text="اختر الفولدر",
    font=("Arial", 14),
    bg="#1e88e5",
    fg="white",
    activebackground="#1565c0",
    activeforeground="white",
    command=choose_folder,
    relief="flat",
    padx=10,
    pady=5,
)
choose_btn.pack(pady=10)

folder_label = tk.Label(
    window,
    textvariable=folder_var,
    bg="#e8f0fe",
    fg="#333",
    font=("Arial", 12),
)
folder_label.pack()

# -----------------------------
#     زر بدء التنظيم
# -----------------------------
organize_btn = tk.Button(
    window,
    text="ابدأ التنظيم",
    font=("Arial", 14),
    bg="#0d47a1",
    fg="white",
    activebackground="#002171",
    activeforeground="white",
    command=start_organizing,
    relief="flat",
    padx=10,
    pady=5,
)
organize_btn.pack(pady=20)

window.mainloop()

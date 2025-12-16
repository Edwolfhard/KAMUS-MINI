import tkinter as tk
from tkinter import messagebox
import json
import threading

# =========================
# THEME SETTINGS
# =========================
BG_MAIN = "#b94e48"
BG_PANEL = "#ffffff"
BTN_COLOR = "#800000"
TEXT_COLOR = "#333333"
FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_LABEL = ("Segoe UI", 10, "bold")
FONT_TEXT = ("Segoe UI", 10)

# =========================
# LOAD DATA
# =========================
def load_dictionary():
    try:
        with open("data_kamus.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        messagebox.showerror("Ralat", f"Gagal membaca data_kamus.json\n{e}")
        return {}

kamus = load_dictionary()
perkataan_semasa = None

# =========================
# AUDIO (SAFE VERSION)
# =========================
def play_audio(word):
    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.setProperty("rate", 150)
        engine.say(word)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        messagebox.showerror("Audio Error", str(e))

def dengar_sebutan():
    if perkataan_semasa:
        threading.Thread(
            target=play_audio,
            args=(perkataan_semasa,),
            daemon=True
        ).start()
    else:
        messagebox.showinfo("Makluman", "Sila pilih perkataan terlebih dahulu.")

# =========================
# DISPLAY ENTRY
# =========================
def paparkan_entri(perkataan):
    global perkataan_semasa
    perkataan_semasa = perkataan
    data = kamus[perkataan]

    text_output.config(state="normal")
    text_output.delete(1.0, tk.END)

    text_output.insert(tk.END, f"LEMA\n{perkataan.upper()}\n\n")
    text_output.insert(tk.END, f"Sebutan (IPA): {data['sebutan']}\n")
    text_output.insert(tk.END, f"Kelas Kata: {data['kelas_kata']}\n\n")

    text_output.insert(tk.END, "DEFINISI\n")
    for i, makna in enumerate(data["definisi"], 1):
        text_output.insert(tk.END, f"Makna {i}: {makna}\n")

    text_output.insert(tk.END, "\nCONTOH AYAT\n")
    for ayat in data["contoh"]:
        text_output.insert(tk.END, f"- {ayat}\n")

    text_output.insert(tk.END, f"\nETIMOLOGI\n{data['etimologi']}\n")
    text_output.insert(tk.END, f"\nSINONIM\n{data['sinonim']}\n")

    text_output.config(state="disabled")

# =========================
# SEARCH
# =========================
def cari_perkataan():
    kata = entry_search.get().lower().strip()
    if kata in kamus:
        paparkan_entri(kata)
    else:
        messagebox.showinfo("Tiada", "Perkataan tidak dijumpai.")

# =========================
# FILTER
# =========================
def tapis_kelas(*args):
    pilihan = kelas_var.get()
    listbox.delete(0, tk.END)

    for k, v in sorted(kamus.items()):
        if pilihan == "Semua" or v["kelas_kata"] == pilihan:
            listbox.insert(tk.END, k)

# =========================
# LIST CLICK
# =========================
def pilih_senarai(event):
    if listbox.curselection():
        paparkan_entri(listbox.get(listbox.curselection()))

# =========================
# WINDOW
# =========================
window = tk.Tk()
window.title("Kamus Mini Loghat Negeri Sembilan")
window.geometry("1000x580")
window.configure(bg=BG_MAIN)

# =========================
# HEADER
# =========================
header = tk.Frame(window, bg=BG_PANEL, pady=10)
header.pack(fill=tk.X, padx=10, pady=(10, 5))

tk.Label(
    header,
    text="Kamus Mini Loghat Negeri Sembilan",
    font=FONT_TITLE,
    bg=BG_PANEL,
    fg=TEXT_COLOR
).pack()

# =========================
# MAIN CONTENT
# =========================
content = tk.Frame(window, bg=BG_MAIN)
content.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

# ===== LEFT PANEL =====
left = tk.Frame(content, bg=BG_PANEL, bd=1, relief="solid")
left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

tk.Label(left, text="Penapisan Kelas Kata", font=FONT_LABEL, bg=BG_PANEL).pack(pady=(10, 5))

kelas_var = tk.StringVar(value="Semua")
kelas_var.trace("w", tapis_kelas)

tk.OptionMenu(left, kelas_var, "Semua", "Kata Nama", "Kata Kerja").pack(pady=5)

tk.Label(left, text="Senarai Lema", font=FONT_LABEL, bg=BG_PANEL).pack(pady=(15, 5))

listbox = tk.Listbox(left, width=25, height=20, font=FONT_TEXT)
listbox.pack(padx=10, pady=5)
listbox.bind("<<ListboxSelect>>", pilih_senarai)

for kata in sorted(kamus.keys()):
    listbox.insert(tk.END, kata)

# ===== RIGHT PANEL =====
right = tk.Frame(content, bg=BG_PANEL, bd=1, relief="solid")
right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

# Search
search_frame = tk.Frame(right, bg=BG_PANEL)
search_frame.pack(pady=10)

entry_search = tk.Entry(search_frame, font=FONT_TEXT, width=30)
entry_search.pack(side=tk.LEFT, padx=5)

tk.Button(
    search_frame,
    text="Cari",
    bg=BTN_COLOR,
    fg="white",
    font=FONT_TEXT,
    relief="flat",
    command=cari_perkataan
).pack(side=tk.LEFT)

# Audio button
tk.Button(
    right,
    text="🔊 Dengar Sebutan",
    bg=BTN_COLOR,
    fg="white",
    font=FONT_TEXT,
    relief="flat",
    command=dengar_sebutan
).pack(pady=5)

# Text Output
text_output = tk.Text(
    right,
    font=FONT_TEXT,
    wrap="word",
    bg="#fafafa",
    fg=TEXT_COLOR,
    state="disabled",
    bd=0
)
text_output.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

window.mainloop()

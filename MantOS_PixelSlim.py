# ----------------------------------------
# MantOS PixelSlim
# ========================================
# Requirements:
# - Python 3.x
# - Pillow (for image processing)
# - tkinter (for GUI interface)
# ----------------------------------------
# Install Required Library:
# pip install pillow
# ----------------------------------------
from PIL import Image
import os
import tkinter as tk

def _apply_mantos_icon(win):
    try:
        import os, sys
        ico_path = ''
        for bd in (
            getattr(sys, '_MEIPASS', ''),
            os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else '',
            os.path.dirname(os.path.abspath(__file__)),
        ):
            if bd:
                cand = os.path.join(bd, 'assets', 'icons', 'my_icon.ico')
                if os.path.isfile(cand):
                    ico_path = cand
                    break
        if not ico_path:
            return
        try:
            if isinstance(win, tk.Tk):
                win.iconbitmap(default=ico_path)
            else:
                win.iconbitmap(ico_path)
        except Exception:
            try:
                win.iconbitmap(ico_path)
            except Exception:
                pass
        try:
            from PIL import Image, ImageTk
            ico = Image.open(ico_path)
            best = ico
            for frame in range(10):
                try:
                    ico.seek(frame)
                    if ico.size[0] > best.size[0]:
                        best = ico.copy()
                except EOFError:
                    break
            p_lg = ImageTk.PhotoImage(best.convert('RGBA').resize((256, 256), Image.LANCZOS))
            p_sm = ImageTk.PhotoImage(best.convert('RGBA').resize((32, 32), Image.LANCZOS))
            win._mantos_icons = (p_lg, p_sm)
            win.wm_iconphoto(isinstance(win, tk.Tk), p_lg, p_sm)
        except Exception:
            pass
    except Exception:
        pass

from tkinter import filedialog, messagebox
import webbrowser

def resize_images():
    input_folder = input_folder_entry.get()
    output_folder = output_folder_entry.get()
    width = width_entry.get().strip()
    height = height_entry.get().strip()

    if not input_folder or not output_folder or not width or not height:
        messagebox.showerror("Error", "Please Fill In All Fields.")
        return

    if not os.path.isdir(input_folder):
        messagebox.showerror("Error", "Invalid Input Folder Path.")
        return

    try:
        target_size = (int(width), int(height))
    except ValueError:
        messagebox.showerror("Error", "Width And Height Must Be Numbers.")
        return

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    supported_formats = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp']
    resized_files = 0

    for filename in os.listdir(input_folder):
        if any(filename.lower().endswith(fmt) for fmt in supported_formats):
            try:
                with Image.open(os.path.join(input_folder, filename)) as img:
                    if img.mode not in ['RGB', 'RGBA']:
                        img = img.convert('RGB')

                    img = img.resize(target_size, Image.Resampling.LANCZOS)
                    output_file = os.path.join(output_folder, f"MantOS_{filename}")
                    img.save(output_file, quality=95, optimize=True)

                    resized_files += 1
            except Exception as e:
                print(f"Error Resizing {filename}: {e}")

    messagebox.showinfo("Operation Completed", f"Resized {resized_files} Images Successfully!")

def browse_input_folder():
    folder = filedialog.askdirectory(title="Select Input Folder")
    if folder:
        input_folder_entry.delete(0, tk.END)
        input_folder_entry.insert(0, folder)

def browse_output_folder():
    folder = filedialog.askdirectory(title="Select Output Folder")
    if folder:
        output_folder_entry.delete(0, tk.END)
        output_folder_entry.insert(0, folder)

try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

try:
    import ctypes
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("MantOS.PixelSlim.1.0")
except Exception:
    pass
window = tk.Tk()
_apply_mantos_icon(window)
window.title("MantOS PixelSlim")
window.configure(bg="#0B1120")
window.resizable(True, True)
window.columnconfigure(0, weight=1)
window.rowconfigure(0, weight=1)

main_card = tk.Frame(window, bg="#111C33", highlightbackground="#1E293B", highlightthickness=1, padx=24, pady=20)
main_card.grid(row=0, column=0, sticky="nsew", padx=18, pady=(18, 10))
main_card.columnconfigure(1, weight=1)

hdr = tk.Frame(main_card, bg="#111C33")
hdr.grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0, 14))
hdr.columnconfigure(0, weight=1)
tk.Label(hdr, text="MantOS PixelSlim", font=("Segoe UI", 16, "bold"), bg="#111C33", fg="#F8FAFC", anchor="w").grid(row=0, column=0, sticky="w")
tk.Label(hdr, text="High-quality batch image resize & compression", font=("Segoe UI", 9), bg="#111C33", fg="#94A3B8", anchor="w").grid(row=1, column=0, sticky="w", pady=(2, 0))
tk.Label(hdr, text="MantOS", font=("Segoe UI", 9, "bold"), bg="#1E3A8A", fg="#93C5FD", padx=10, pady=3).grid(row=0, column=1, rowspan=2, sticky="e")

tk.Frame(main_card, bg="#1E293B", height=1).grid(row=1, column=0, columnspan=3, sticky="ew", pady=(0, 14))
tk.Label(main_card, text="Input Folder", font=("Segoe UI", 10, "bold"), bg="#111C33", fg="#CBD5E1", anchor="w").grid(row=2, column=0, sticky="w", padx=(0, 12), pady=6)
input_folder_entry = tk.Entry(main_card, font=("Segoe UI", 11), bg="#0F172A", fg="#F8FAFC", insertbackground="#60A5FA", relief="flat", highlightbackground="#334155", highlightcolor="#3B82F6", highlightthickness=1)
input_folder_entry.grid(row=2, column=1, sticky="ew", pady=6, ipady=6)
tk.Button(main_card, text="Browse", command=browse_input_folder, font=("Segoe UI", 10, "bold"), bg="#1E293B", fg="#E2E8F0", activebackground="#334155", activeforeground="#FFFFFF", relief="flat", padx=14, pady=5, cursor="hand2").grid(row=2, column=2, sticky="e", padx=(10, 0), pady=6)
tk.Label(main_card, text="Output Folder", font=("Segoe UI", 10, "bold"), bg="#111C33", fg="#CBD5E1", anchor="w").grid(row=3, column=0, sticky="w", padx=(0, 12), pady=6)
output_folder_entry = tk.Entry(main_card, font=("Segoe UI", 11), bg="#0F172A", fg="#F8FAFC", insertbackground="#60A5FA", relief="flat", highlightbackground="#334155", highlightcolor="#3B82F6", highlightthickness=1)
output_folder_entry.grid(row=3, column=1, sticky="ew", pady=6, ipady=6)
tk.Button(main_card, text="Browse", command=browse_output_folder, font=("Segoe UI", 10, "bold"), bg="#1E293B", fg="#E2E8F0", activebackground="#334155", activeforeground="#FFFFFF", relief="flat", padx=14, pady=5, cursor="hand2").grid(row=3, column=2, sticky="e", padx=(10, 0), pady=6)
dim_frame = tk.Frame(main_card, bg="#111C33")
dim_frame.grid(row=4, column=0, columnspan=3, sticky="ew", pady=8)
dim_frame.columnconfigure(1, weight=1)
dim_frame.columnconfigure(3, weight=1)
tk.Label(dim_frame, text="Width:", font=("Segoe UI", 10, "bold"), bg="#111C33", fg="#CBD5E1").grid(row=0, column=0, sticky="w", padx=(0, 6))
width_entry = tk.Entry(dim_frame, width=8, font=("Segoe UI", 11), bg="#0F172A", fg="#F8FAFC", insertbackground="#60A5FA", relief="flat", highlightbackground="#334155", highlightcolor="#3B82F6", highlightthickness=1)
width_entry.insert(0, "1024")
width_entry.grid(row=0, column=1, sticky="ew", padx=(0, 14), ipady=5)
tk.Label(dim_frame, text="Height:", font=("Segoe UI", 10, "bold"), bg="#111C33", fg="#CBD5E1").grid(row=0, column=2, sticky="w", padx=(0, 6))
height_entry = tk.Entry(dim_frame, width=8, font=("Segoe UI", 11), bg="#0F172A", fg="#F8FAFC", insertbackground="#60A5FA", relief="flat", highlightbackground="#334155", highlightcolor="#3B82F6", highlightthickness=1)
height_entry.insert(0, "1024")
height_entry.grid(row=0, column=3, sticky="ew", ipady=5)
def open_help_window():
    help_win = tk.Toplevel(window)
    _apply_mantos_icon(help_win)
    help_win.title("How to Use - MantOS PixelSlim")
    help_win.configure(bg="#0B1120")
    help_win.resizable(True, True)
    help_win.columnconfigure(0, weight=1)
    help_win.rowconfigure(0, weight=1)
    help_win.transient(window)
    hcard = tk.Frame(help_win, bg="#111C33", highlightbackground="#1E293B", highlightthickness=1, padx=22, pady=18)
    hcard.grid(row=0, column=0, sticky="nsew", padx=16, pady=16)
    hcard.columnconfigure(0, weight=1)
    hcard.rowconfigure(2, weight=1)
    hhdr = tk.Frame(hcard, bg="#111C33")
    hhdr.grid(row=0, column=0, sticky="ew", pady=(0, 12))
    hhdr.columnconfigure(0, weight=1)
    tk.Label(hhdr, text="How to Use - MantOS PixelSlim", font=("Segoe UI", 14, "bold"), bg="#111C33", fg="#F8FAFC", anchor="w").grid(row=0, column=0, sticky="w")
    tk.Label(hhdr, text="MantOS", font=("Segoe UI", 9, "bold"), bg="#1E3A8A", fg="#93C5FD", padx=10, pady=3).grid(row=0, column=1, sticky="e")
    tk.Frame(hcard, bg="#1E293B", height=1).grid(row=1, column=0, sticky="ew", pady=(0, 12))
    tframe = tk.Frame(hcard, bg="#0F172A", highlightbackground="#334155", highlightthickness=1)
    tframe.grid(row=2, column=0, sticky="nsew")
    tframe.columnconfigure(0, weight=1)
    tframe.rowconfigure(0, weight=1)
    hsb = tk.Scrollbar(tframe, orient="vertical")
    hsb.grid(row=0, column=1, sticky="ns")
    hbox = tk.Text(tframe, wrap="word", font=("Segoe UI", 10), bg="#0F172A", fg="#E2E8F0", relief="flat", padx=14, pady=12, borderwidth=0, highlightthickness=0, yscrollcommand=hsb.set, height=11, width=54)
    hbox.grid(row=0, column=0, sticky="nsew")
    hsb.config(command=hbox.yview)
    hbox.insert("1.0", 'MantOS PixelSlim - How to Use\n\n1. Choose Input Folder and Output Folder.\n2. Enter target Width and Height in pixels.\n3. Click Resize & Compress.\n\nOutput:\n- Saves LANCZOS-resized optimized images as MantOS_<filename> in Output Folder.')
    hbox.config(state="disabled")
    tk.Button(hcard, text="Close", command=help_win.destroy, font=("Segoe UI", 10, "bold"), bg="#2563EB", fg="#FFFFFF", activebackground="#3B82F6", activeforeground="#FFFFFF", relief="flat", padx=20, pady=8, cursor="hand2").grid(row=3, column=0, sticky="ew", pady=(14, 0))
    help_win.update_idletasks()
    _psw = help_win.winfo_screenwidth()
    _psh = help_win.winfo_screenheight()
    _hw = max(500, min(help_win.winfo_reqwidth() + 20, _psw - 80))
    _hh = max(320, min(help_win.winfo_reqheight() + 20, _psh - 80))
    help_win.minsize(440, 280)
    help_win.geometry(f"{_hw}x{_hh}+{(_psw - _hw)//2}+{(_psh - _hh)//2}")

btn_frame = tk.Frame(main_card, bg="#111C33")
btn_frame.grid(row=5, column=0, columnspan=3, sticky="ew", pady=(14, 2))
btn_frame.columnconfigure(0, weight=2)
btn_frame.columnconfigure(1, weight=1)
btn_frame.columnconfigure(2, weight=1)
tk.Button(btn_frame, text="Resize & Compress", command=resize_images, font=("Segoe UI", 10, "bold"), bg="#2563EB", fg="#FFFFFF", activebackground="#3B82F6", activeforeground="#FFFFFF", relief="flat", padx=16, pady=9, cursor="hand2").grid(row=0, column=0, sticky="ew", padx=(0, 8))
tk.Button(btn_frame, text="Help", command=open_help_window, font=("Segoe UI", 10, "bold"), bg="#1E3A8A", fg="#E2E8F0", activebackground="#2563EB", activeforeground="#FFFFFF", relief="flat", padx=16, pady=9, cursor="hand2").grid(row=0, column=1, sticky="ew", padx=(4, 4))
tk.Button(btn_frame, text="Exit", command=window.quit, font=("Segoe UI", 10, "bold"), bg="#1E293B", fg="#CBD5E1", activebackground="#334155", activeforeground="#FFFFFF", relief="flat", padx=16, pady=9, cursor="hand2").grid(row=0, column=2, sticky="ew", padx=(8, 0))

def open_instagram(event):
    webbrowser.open("https://github.com/mantrariziya")

def open_telegram(event):
    webbrowser.open("https://mantos.in/")

footer_frame = tk.Frame(window, bg="#0B1120")
footer_frame.grid(row=1, column=0, sticky="ew", padx=18, pady=(0, 12))
footer_frame.columnconfigure(0, weight=1)
footer_frame.columnconfigure(1, weight=1)
left_footer = tk.Label(footer_frame, text="© 2026 | A product by MantOS", font=("Segoe UI", 9), fg="#60A5FA", bg="#0B1120", anchor="w", cursor="hand2")
left_footer.grid(row=0, column=0, sticky="w")
left_footer.bind("<Button-1>", open_telegram)
right_footer = tk.Label(footer_frame, text="Developed By - Mantra Riziya", font=("Segoe UI", 9, "bold"), fg="#94A3B8", bg="#0B1120", anchor="e", cursor="hand2")
right_footer.grid(row=0, column=1, sticky="e")
right_footer.bind("<Button-1>", open_instagram)

window.update_idletasks()
_sw = window.winfo_screenwidth()
_sh = window.winfo_screenheight()
_rw = max(580, min(window.winfo_reqwidth() + 24, _sw - 80))
_rh = max(230, min(window.winfo_reqheight() + 16, _sh - 80))
window.minsize(min(480, _rw), _rh)
window.geometry(f"{_rw}x{_rh}+{(_sw - _rw)//2}+{(_sh - _rh)//2}")
window.mainloop()

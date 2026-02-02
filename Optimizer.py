import customtkinter as ctk
import subprocess
import threading
import time
import os

# Konfigurasi Tema
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class AndroidOptimizerFinal(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Gemini Android Toolkit Pro v1.1")
        self.geometry("600x850")
        self.resizable(False, False)

        # --- HEADER & KONEKSI ---
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(pady=20)
        
        self.title_label = ctk.CTkLabel(self.header_frame, text="ANDROID OPTIMIZER PRO", font=("Segoe UI", 26, "bold"))
        self.title_label.pack()
        
        self.status_dot = ctk.CTkLabel(self.header_frame, text="● Mencari Perangkat...", text_color="yellow", font=("Segoe UI", 13, "bold"))
        self.status_dot.pack()

        # --- PANEL 1: STATUS DNS (CEK OTOMATIS) ---
        self.status_frame = ctk.CTkFrame(self)
        self.status_frame.pack(pady=10, padx=30, fill="x")
        
        self.dns_info_label = ctk.CTkLabel(self.status_frame, text="STATUS DNS PRIBADI DI HP:", font=("Segoe UI", 12))
        self.dns_info_label.pack(pady=(10, 0))
        
        self.dns_status_val = ctk.CTkLabel(self.status_frame, text="Disconnected", font=("Segoe UI", 16, "bold"), text_color="gray")
        self.dns_status_val.pack(pady=(5, 10))

        self.btn_check = ctk.CTkButton(self.status_frame, text="CEK STATUS DNS SEKARANG", command=self.start_check_dns, height=35, fg_color="#34495e")
        self.btn_check.pack(pady=10, padx=20, fill="x")

        # --- PANEL 2: AD-BLOCK (ADGUARD) ---
        self.ad_frame = ctk.CTkFrame(self)
        self.ad_frame.pack(pady=10, padx=30, fill="x")

        self.ad_title = ctk.CTkLabel(self.ad_frame, text="🛡️ PERLINDUNGAN IKLAN", font=("Segoe UI", 14, "bold"))
        self.ad_title.pack(pady=10)

        self.btn_dns = ctk.CTkButton(self.ad_frame, text="AKTIFKAN ADGUARD DNS (OTOMATIS)", 
                                     command=self.start_dns, fg_color="#2ecc71", hover_color="#27ae60", height=45)
        self.btn_dns.pack(pady=5, padx=20, fill="x")

        self.btn_reset = ctk.CTkButton(self.ad_frame, text="MATIKAN AD-BLOCK (RESET DEFAULT)", 
                                       command=self.start_reset, fg_color="transparent", border_width=2, height=40)
        self.btn_reset.pack(pady=10, padx=20, fill="x")

        # --- PANEL 3: CLEANER ---
        self.clean_frame = ctk.CTkFrame(self)
        self.clean_frame.pack(pady=10, padx=30, fill="x")

        self.clean_title = ctk.CTkLabel(self.clean_frame, text="🧹 PEMBERSIH SISTEM", font=("Segoe UI", 14, "bold"))
        self.clean_title.pack(pady=10)

        self.btn_clear = ctk.CTkButton(self.clean_frame, text="BERSIHKAN SEMUA DATA BROWSER", 
                                       command=self.start_clean, fg_color="#e74c3c", hover_color="#c0392b", height=45)
        self.btn_clear.pack(pady=10, padx=20, fill="x")

        # --- PROGRESS & LOG ---
        self.progress_bar = ctk.CTkProgressBar(self, width=540)
        self.progress_bar.pack(pady=20)
        self.progress_bar.set(0)

        self.console = ctk.CTkTextbox(self, width=540, height=180, font=("Consolas", 12), fg_color="#1a1a1a")
        self.console.pack(pady=10, padx=20)
        
        # Thread untuk cek koneksi USB secara real-time
        self.log("Sistem Siap. Silakan hubungkan HP.")
        threading.Thread(target=self.check_connection_loop, daemon=True).start()

    def log(self, msg):
        self.console.configure(state="normal")
        self.console.insert("end", f"> {msg}\n")
        self.console.see("end")
        self.console.configure(state="disabled")

    def check_connection_loop(self):
        while True:
            try:
                res = subprocess.run("adb devices", shell=True, capture_output=True, text=True)
                lines = res.stdout.strip().split('\n')
                if len(lines) > 1 and "device" in lines[1]:
                    self.status_dot.configure(text="● HP TERHUBUNG", text_color="#2ecc71")
                else:
                    self.status_dot.configure(text="● HP TERPUTUS", text_color="red")
                    self.dns_status_val.configure(text="Offline", text_color="gray")
            except: pass
            time.sleep(2)

    # --- FITUR CEK DNS ---
    def start_check_dns(self):
        threading.Thread(target=self.check_dns_logic).start()

    def check_dns_logic(self):
        self.log("Membaca pengaturan DNS di perangkat...")
        res = subprocess.run("adb shell settings get global private_dns_specifier", shell=True, capture_output=True, text=True)
        dns_val = res.stdout.strip()
        
        if dns_val == "dns.adguard.com":
            self.dns_status_val.configure(text="AKTIF: AdGuard DNS", text_color="#2ecc71")
            self.log("Status: HP sudah terlindungi AdGuard.")
        elif dns_val in ["null", "null\n", ""]:
            self.dns_status_val.configure(text="OFF: Mode Otomatis", text_color="white")
            self.log("Status: DNS Pribadi mati (Iklan mungkin muncul).")
        else:
            self.dns_status_val.configure(text=f"Custom: {dns_val}", text_color="orange")
            self.log(f"Status: Terdeteksi DNS lain ({dns_val}).")

    # --- FITUR AKTIVASI ADGUARD ---
    def start_dns(self):
        threading.Thread(target=self.apply_dns_logic).start()

    def apply_dns_logic(self):
        self.log("Mengaktifkan Private DNS AdGuard...")
        self.progress_bar.set(0.3)
        # Set mode ke hostname
        subprocess.run("adb shell settings put global private_dns_mode hostname", shell=True)
        self.progress_bar.set(0.6)
        # Isi otomatis dns.adguard.com
        subprocess.run("adb shell settings put global private_dns_specifier dns.adguard.com", shell=True)
        self.progress_bar.set(1.0)
        self.log("SUKSES: DNS AdGuard terpasang otomatis.")
        self.check_dns_logic()

    # --- FITUR RESET ---
    def start_reset(self):
        threading.Thread(target=self.reset_logic).start()

    def reset_logic(self):
        self.log("Mereset DNS ke pengaturan awal...")
        subprocess.run("adb shell settings put global private_dns_mode opportunistic", shell=True)
        subprocess.run("adb shell settings delete global private_dns_specifier", shell=True)
        self.progress_bar.set(0)
        self.log("SUKSES: DNS HP kembali ke Otomatis.")
        self.check_dns_logic()

    # --- FITUR CLEANER ---
    def start_clean(self):
        threading.Thread(target=self.clean_logic).start()

    def clean_logic(self):
        browsers = ["com.android.chrome", "com.microsoft.emmx", "org.mozilla.firefox", "com.brave.browser"]
        self.log("Membersihkan cache iklan & data browser...")
        for i, pkg in enumerate(browsers):
            self.log(f"Proses: {pkg}")
            subprocess.run(f"adb shell pm clear {pkg}", shell=True)
            self.progress_bar.set((i + 1) / len(browsers))
        self.log("PEMBERSIHAN SELESAI! Browser segar kembali.")

if __name__ == "__main__":
    app = AndroidOptimizerFinal()
    app.mainloop()

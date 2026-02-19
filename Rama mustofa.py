import tkinter as tk
from tkinter import messagebox

# Data soal (pertanyaan, pilihan, jawaban benar)
soal = [
    {
        "pertanyaan": "Apa ibu kota Indonesia?",
        "pilihan": ["Jakarta", "Bandung", "Surabaya", "Medan"],
        "jawaban": "Jakarta"
    },
    {
        "pertanyaan": "Hasil dari 5 + 3 adalah?",
        "pilihan": ["5", "8", "10", "12"],
        "jawaban": "8"
    },
    {
        "pertanyaan": "Siapa Dosen Pengampu Matakuliah Pemograman Dasar 2?",
        "pilihan": ["Ali Rahman", "Sigit Aulia", "Sri Ananda", "Hamdan"],
        "jawaban": "Hamdan"
    },
    {
        "pertanyaan": "Juruan Apa yang Anda Pilih Saat ini?",
        "pilihan": ["Ilmu Komputer", "Sistem Informasi", "Hukum", "Akuntansi"],
        "jawaban": "Ilmu Komputer"
    },
    {
        "pertanyaan": "Apakah Anda Paham dengan Matakuliah Pemograman Dasar?",
        "pilihan": ["Sedikit Paham", "Paham", "Tidak Paham", "Sangat Paham"],
        "jawaban": "Paham"
    }
    
]

class UjianApp:
    def __init__(self, master):
        self.master = master
        master.title("Aplikasi Soal Ujian")

        self.index_soal = 0
        self.skor = 0
        self.jawaban = tk.StringVar()

        self.label_pertanyaan = tk.Label(master, text="", font=("Arial", 14))
        self.label_pertanyaan.pack(pady=20)

        self.pilihan = []
        for i in range(4):
            rb = tk.Radiobutton(master, text="", variable=self.jawaban, value="", font=("Arial", 12))
            rb.pack(anchor="w", padx=20)
            self.pilihan.append(rb)

        self.btn_next = tk.Button(master, text="Lanjut", command=self.next_soal)
        self.btn_next.pack(pady=20)

        self.tampilkan_soal()

    def tampilkan_soal(self):
        if self.index_soal < len(soal):
            data_soal = soal[self.index_soal]
            self.label_pertanyaan.config(text=data_soal["pertanyaan"])

            for i, pilihan in enumerate(data_soal["pilihan"]):
                self.pilihan[i].config(text=pilihan, value=pilihan)
            self.jawaban.set(None)  # Reset pilihan
        else:
            self.selesai_ujian()

    def next_soal(self):
        if not self.jawaban.get():
            messagebox.showwarning("Peringatan", "Silakan pilih jawaban dulu.")
            return

        if self.jawaban.get() == soal[self.index_soal]["jawaban"]:
            self.skor += 1
        
        self.index_soal += 1
        self.tampilkan_soal()

    def selesai_ujian(self):
      messagebox.showinfo("Hasil Ujian", f"Skor akhir Anda: {self.skor}/{len(soal)}")
      self.master.destroy()

root = tk.Tk()
app = UjianApp(root)
root.mainloop()
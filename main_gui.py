# FILE 3: main_gui.py
import tkinter as tk
from tkinter import ttk, messagebox
import time
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Import modul buatan sendiri
from palindrome_adt import PalindromeADT
from benchmark_engine import BenchmarkEngine


class PalindromeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tugas Besar: Analisis Kompleksitas Algoritma (Modular)")
        self.root.geometry("1200x800")

        self.setup_ui()

    def setup_ui(self):
        # Frame Utama
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- BAGIAN 1: DEMO MANUAL ---
        demo_frame = ttk.LabelFrame(main_frame, text="1. Uji Coba Manual (Single Run)", padding="10")
        demo_frame.pack(fill=tk.X, pady=5)

        input_frame = ttk.Frame(demo_frame)
        input_frame.pack(fill=tk.X)

        ttk.Label(input_frame, text="Masukkan Angka:").pack(side=tk.LEFT, padx=5)
        self.entry_num = ttk.Entry(input_frame, width=30)
        self.entry_num.pack(side=tk.LEFT, padx=5)

        btn_frame = ttk.Frame(demo_frame)
        btn_frame.pack(fill=tk.X, pady=5)

        ttk.Button(btn_frame, text="Cek Iteratif", command=self.demo_iterative).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cek Rekursif", command=self.demo_recursive).pack(side=tk.LEFT, padx=5)

        self.lbl_result = ttk.Label(demo_frame, text="Hasil: -", font=("Arial", 11, "bold"))
        self.lbl_result.pack(anchor="w", padx=5, pady=5)

        # --- BAGIAN 2: BENCHMARK ---
        analysis_frame = ttk.LabelFrame(main_frame, text="2. Benchmark & Analisis Data", padding="10")
        analysis_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        # Kontrol Input
        ctrl_frame = ttk.Frame(analysis_frame)
        ctrl_frame.pack(fill=tk.X, pady=5)

        ttk.Label(ctrl_frame, text="Max Digit:").pack(side=tk.LEFT, padx=5)
        self.entry_max_digits = ttk.Entry(ctrl_frame, width=8)
        self.entry_max_digits.insert(0, "2000")
        self.entry_max_digits.pack(side=tk.LEFT, padx=5)

        ttk.Label(ctrl_frame, text="Interval (mulai 100):").pack(side=tk.LEFT, padx=5)
        self.entry_step = ttk.Entry(ctrl_frame, width=8)
        self.entry_step.insert(0, "100")
        self.entry_step.pack(side=tk.LEFT, padx=5)

        ttk.Label(ctrl_frame, text="Looping (Avg):").pack(side=tk.LEFT, padx=5)
        self.entry_loop = ttk.Entry(ctrl_frame, width=8)
        self.entry_loop.insert(0, "1000")
        self.entry_loop.pack(side=tk.LEFT, padx=5)

        ttk.Button(ctrl_frame, text="MULAI BENCHMARK", command=self.run_benchmark).pack(side=tk.LEFT, padx=20)

        self.lbl_status = ttk.Label(ctrl_frame, text="Status: Siap", foreground="gray")
        self.lbl_status.pack(side=tk.LEFT, padx=10)

        # Area Tampilan (Grafik & Tabel)
        display_frame = ttk.Frame(analysis_frame)
        display_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        # Grafik
        self.plot_frame = ttk.Frame(display_frame)
        self.plot_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        self.fig, self.ax = plt.subplots(figsize=(5, 4))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Tabel
        table_container = ttk.Frame(display_frame, width=350)
        table_container.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_y = ttk.Scrollbar(table_container, orient=tk.VERTICAL)

        cols = ("digit", "iter", "recur")
        self.tree = ttk.Treeview(table_container, columns=cols, show="headings", yscrollcommand=scroll_y.set)
        self.tree.heading("digit", text="Jml Digit")
        self.tree.heading("iter", text="Iteratif (µs)")
        self.tree.heading("recur", text="Rekursif (µs)")
        self.tree.column("digit", width=80, anchor="center")
        self.tree.column("iter", width=100, anchor="e")
        self.tree.column("recur", width=100, anchor="e")

        scroll_y.config(command=self.tree.yview)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    # --- LOGIC HANDLER ---
    def get_input_val(self):
        try:
            return int(self.entry_num.get())
        except:
            return None

    def demo_iterative(self):
        val = self.get_input_val()
        if val is None: return

        start = time.perf_counter()
        res = PalindromeADT.is_iterative(val)
        dur = (time.perf_counter() - start) * 1000

        self.lbl_result.config(text=f"[Iteratif] {'Palindrome' if res else 'Bukan'} | {dur:.5f} ms", foreground="blue")

    def demo_recursive(self):
        val = self.get_input_val()
        if val is None: return
        try:
            start = time.perf_counter()
            res = PalindromeADT.is_recursive(val)
            dur = (time.perf_counter() - start) * 1000
            self.lbl_result.config(text=f"[Rekursif] {'Palindrome' if res else 'Bukan'} | {dur:.5f} ms",
                                   foreground="red")
        except RecursionError:
            self.lbl_result.config(text="Error: Stack Overflow", foreground="red")

    def run_benchmark(self):
        try:
            max_digits = int(self.entry_max_digits.get())
            step = int(self.entry_step.get())
            loops = int(self.entry_loop.get())
        except ValueError:
            messagebox.showerror("Error", "Input tidak valid.")
            return

        # Bersihkan Grafik & Tabel
        self.ax.clear()
        self.ax.set_title("Menunggu Data...")
        self.canvas.draw()
        for row in self.tree.get_children(): self.tree.delete(row)

        x_data, y_iter, y_recur = [], [], []

        # 1. Dapatkan interval dari BenchmarkEngine
        digit_intervals = BenchmarkEngine.generate_intervals(max_digits, step)
        total_steps = len(digit_intervals)

        self.lbl_status.config(text="Sedang berjalan...", foreground="blue")
        self.root.update()

        # 2. Looping Benchmark
        for i, digit in enumerate(digit_intervals):
            # Panggil engine untuk mengukur waktu
            avg_i, avg_r = BenchmarkEngine.measure_performance(digit, loops)

            x_data.append(digit)
            y_iter.append(avg_i)
            y_recur.append(avg_r)

            # Update UI
            val_r_str = f"{avg_r:.2f}" if avg_r is not None else "Error"
            self.tree.insert("", "end", values=(digit, f"{avg_i:.2f}", val_r_str))
            self.tree.yview_moveto(1)  # Auto scroll

            percent = int(((i + 1) / total_steps) * 100)
            self.lbl_status.config(text=f"Progress: {percent}% ({digit} digit)")
            self.root.update()

        # 3. Final Plotting
        self.ax.clear()
        self.ax.plot(x_data, y_iter, label='Iteratif', color='blue', marker='o', markersize=4)

        valid_x = [x for k, x in enumerate(x_data) if y_recur[k] is not None]
        valid_y = [y for y in y_recur if y is not None]
        self.ax.plot(valid_x, valid_y, label='Rekursif', color='red', linestyle='--', marker='x', markersize=4)

        self.ax.set_title(f"Benchmark: Iteratif vs Rekursif ({loops}x Avg)")
        self.ax.set_xlabel("Jumlah Digit")
        self.ax.set_ylabel("Waktu (µs)")
        self.ax.legend()
        self.ax.grid(True, alpha=0.5)
        self.canvas.draw()

        self.lbl_status.config(text="Selesai.", foreground="green")


if __name__ == "__main__":
    root = tk.Tk()
    app = PalindromeApp(root)
    root.mainloop()
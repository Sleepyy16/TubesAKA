# FILE 2: benchmark_engine.py
import time
from palindrome_adt import PalindromeADT


class BenchmarkEngine:
    """
    Kelas untuk menangani proses benchmarking dan perhitungan waktu.
    """

    @staticmethod
    def generate_intervals(max_digits, step):
        """
        Membuat list interval digit (misal: 10, 100, 200...)
        """
        # Logic: Mulai dari 10, lalu lanjut kelipatan step
        intervals = [10]
        current = step
        while current <= max_digits:
            intervals.append(current)
            current += step

        # Hapus duplikat & sort (jaga-jaga jika step=10)
        return sorted(list(set(intervals)))

    @staticmethod
    def measure_performance(digit_size, loops):
        """
        Mengukur rata-rata waktu eksekusi untuk ukuran digit tertentu.
        Mengembalikan tuple: (avg_iterative_time, avg_recursive_time)
        """
        # Generate satu angka random untuk ukuran digit ini
        num = PalindromeADT.generate_random_number(digit_size)

        # 1. Ukur Iteratif
        start_time = time.perf_counter()
        for _ in range(loops):
            PalindromeADT.is_iterative(num)
        total_time = time.perf_counter() - start_time
        avg_iter = (total_time / loops) * 1_000_000  # ke microseconds

        # 2. Ukur Rekursif
        avg_recur = None
        try:
            start_time = time.perf_counter()
            for _ in range(loops):
                PalindromeADT.is_recursive(num)
            total_time = time.perf_counter() - start_time
            avg_recur = (total_time / loops) * 1_000_000  # ke microseconds
        except RecursionError:
            avg_recur = None  # Menandakan error/stack overflow

        return avg_iter, avg_recur
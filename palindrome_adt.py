# FILE 1: palindrome_adt.py
import sys
import random

# Meningkatkan batas rekursi
sys.setrecursionlimit(20000)

class PalindromeADT:
    """
    Abstract Data Type untuk operasi Palindrome.
    """
    @staticmethod
    def is_iterative(n):
        """Mengecek palindrome secara iteratif (looping)."""
        if n < 0: return False
        temp_n = n
        reversed_num = 0

        while temp_n > 0:
            digit = temp_n % 10
            reversed_num = (reversed_num * 10) + digit
            temp_n = temp_n // 10

        return n == reversed_num

    @staticmethod
    def is_recursive(n, temp_n=None, reversed_val=0):
        """
        Mengecek palindrome secara rekursif TANPA fungsi pembantu eksternal.
        Menggunakan default parameters untuk menyimpan state.
        """
        # 1. Pengecekan awal (untuk input negatif)
        if n < 0: return False

        # 2. Inisialisasi: Jika ini panggilan pertama, set temp_n = n
        if temp_n is None:
            temp_n = n

        # 3. Base Case: Jika angka temp_n sudah habis (jadi 0)
        # Bandingkan angka asli (n) dengan hasil balikan (reversed_val)
        if temp_n == 0:
            return n == reversed_val

        # 4. Recursive Step (Ekor Rekursif)
        # - Ambil digit terakhir dari temp_n
        digit = temp_n % 10
        # - Masukkan ke reversed_val
        new_reversed = (reversed_val * 10) + digit
        # - Panggil diri sendiri dengan temp_n yang sudah dipotong
        return PalindromeADT.is_recursive(n, temp_n // 10, new_reversed)

    @staticmethod
    def generate_random_number(n_digits):
        """Menghasilkan angka acak dengan jumlah digit n."""
        # Menghindari error jika n_digits=1 (range 1-9)
        if n_digits == 1:
            return random.randint(0, 9)

        start = 10 ** (n_digits - 1)
        end = (10 ** n_digits) - 1
        return random.randint(start, end)
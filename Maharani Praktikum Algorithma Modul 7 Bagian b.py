# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 19:25:24 2025

@author: Maharani
"""

def ordinal(n):
    n = int(n)
    if 10 <= n % 100 <= 20:
        suffix = 'th'
    else:
        suffix_dict = {1: 'st', 2: 'nd', 3: 'rd'}
        suffix = suffix_dict.get(n % 10, 'th')
    return f"({n}, '{suffix}')"

print("Ordinal Number")
print("ketik 0 untuk mengentikan program")

while True:
    try:
        angka = input("masukkan angka: ")
        angka = int(angka)
        
        if angka == 0:
            print("(0, 'th')")
            print("terima kasih telah menggunakan program saya")
            break
        
        print(ordinal(angka))
    
    except ValueError:
        print("Input tidak valid! Masukkan angka.")
    except KeyboardInterrupt:
        print("\nProgram dihentikan.")
        break
    
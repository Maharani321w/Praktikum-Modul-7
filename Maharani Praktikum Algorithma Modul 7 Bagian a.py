# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 19:27:54 2025

@author: Maharani
"""

def cek_prima(bilangan):
    """
    Fungsi untuk mengecek apakah bilangan adalah bilangan prima
    Parameter: bilangan (int)
    Return: True jika prima, False jika bukan prima
    """
    
    if bilangan < 2:
        return False
    
    
    if bilangan == 2:
        return True
    
    
    if bilangan % 2 == 0:
        return False
    
    
    i = 3
    while i * i <= bilangan:
        if bilangan % i == 0:
            return False
        i += 2
    
    return True

def tampilkan_hasil(angka):
    """
    Fungsi untuk menampilkan hasil pengecekan bilangan prima
    Parameter: angka (int)
    Return: None (hanya menampilkan output)
    """
    if cek_prima(angka):
        print(f"{angka} adalah bilangan prima")
    else:
        print(f"{angka} bukan bilangan prima")

try:
    bilangan_input = int(input("Masukkan bilangan bulat: "))
    tampilkan_hasil(bilangan_input)
except ValueError:
    print("Error: Masukkan bilangan bulat yang valid!")

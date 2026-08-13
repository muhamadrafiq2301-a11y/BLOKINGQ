import random

print("=== GAME TEBAK ANGKA ===")
print("Tebak angka dari 1 - 20")
print("Kamu hanya punya 5 nyawa!")

# generate angka rahasia
rahasia = random.randint(1, 20)
nyawa = 5

while nyawa > 0:
    try:
        tebak = int(input("Masukkan tebakanmu: "))
    except ValueError:
        print("Masukkan angka yang valid!")
        continue

    if tebak == rahasia:
        print("🎉 Selamat! Kamu menebak dengan benar!")
        break
    elif tebak < rahasia:
        nyawa -= 1
        print("Terlalu kecil! Nyawa tersisa:", nyawa)
    elif tebak > rahasia:
        nyawa -= 1
        print("Terlalu besar! Nyawa tersisa:", nyawa)

if nyawa == 0:
    print("💀 Kamu kalah. Angka rahasianya adalah", rahasia)
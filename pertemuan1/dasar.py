kode = int(input("Masukkan kode layanan (1/2/3): "))

match kode:
    case 1:
        print("Layanan Reguler")

    case 2:
        print("Layanan Ekspres")

    case 3:
        print("Layanan Prioritas")

    case _:
        print("Kode layanan tidak tersedia")

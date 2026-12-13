# Labirent Oyunu
# 0 = Bos yol, 1 = Duvar, 2 = Baslangic, 3 = Cikis

labirent = [
    [2, 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 1],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 1, 3]
]

x = 0  # oyuncunun bulundugu satir
y = 0  # oyuncunun bulundugu sutun

for adim in range(1000):

    # Labirenti ekrana yazdir
    for i in range(5):
        for j in range(5):
            if i == x and j == y:
                print("P", end=" ")
            elif labirent[i][j] == 1:
                print("#", end=" ")
            elif labirent[i][j] == 3:
                print("C", end=" ")
            else:
                print(".", end=" ")
        print()

    print()
    print("W: Yukari")
    print("S: Asagi")
    print("A: Sol")
    print("D: Sag")
    print()

    hareket = input("Hareket: ")
    print()

    # Gidilmek istenen yeni konum
    yeni_x = x
    yeni_y = y
    gecerli = 1

    if hareket == "W" or hareket == "w":
        yeni_x = x - 1
    elif hareket == "S" or hareket == "s":
        yeni_x = x + 1
    elif hareket == "A" or hareket == "a":
        yeni_y = y - 1
    elif hareket == "D" or hareket == "d":
        yeni_y = y + 1
    else:
        gecerli = 0

    # Kontroller
    if gecerli == 0:
        print("Gecersiz tus! Lutfen W, A, S veya D girin.")
        print()
    elif yeni_x < 0 or yeni_x > 4 or yeni_y < 0 or yeni_y > 4:
        print("Labirentin disina cikamazsiniz!")
        print()
    elif labirent[yeni_x][yeni_y] == 1:
        print("Orasi duvar, gecemezsiniz!")
        print()
    else:
        labirent[x][y] = 0  # geride kalan hucre bos yol (.) olur
        x = yeni_x
        y = yeni_y

        if labirent[x][y] == 3:
            print("Tebrikler! Cikisi buldunuz.")
            break

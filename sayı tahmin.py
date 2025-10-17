import random
sayi=random.randint(1,100)
sayac=0
while True:
    tahmin=int(input("Sayıyı Tahmin Et "))
    sayac+=1

    if tahmin>sayi:
        print("Sayıyı küçültün")
    elif tahmin<sayi:
        print("Sayıyı büyütün")
    else:
        print("Sayıyı doğru tahmin ettiniz!!!")
        print(sayac,"denemede buldunuz")

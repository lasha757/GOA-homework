#evens=[2 ,4 ,6 ,8 ,10 ,12 ,14]
#for num in range(0,7):
#1    evens[num]=evens[num] * 2
#print(evens)


#2) გაქვთ სია რომელშიც მოცემულია 40-იდან 50-მდე რიცხვები. თქვენ მოხმარებელს ეკითხებით საიძიებელ ელემენტს, ამოცანაა დაუბეჭდოთ სიაში საძიებელი ელემენტის ინდექსი. თუ ასეთ საერთოდ ვერ იპოვეთ მაშინ დაუბეჭდეთ -1
number=[40,41,42,43,44,45,46,47,48,49]
user=int(input("number:"))
found=False
for index in range(0,10):
    if number[index] == user:
        print(index)
        found=True
        break
if found == False:
    print(-1)
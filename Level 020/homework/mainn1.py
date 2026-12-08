#5) შექმენით სია numbers = [15, 4, 23, 8, 42, 10, 7], დაადეკლარირეთ ცვლადი count რომლის საწყისი მნიშვნელობა იქნება 0, for ციკლისა და პირობითი განცხადების საშუალებით დაითვალეთ რამდენი რიცხვია სიაში 10-ზე მეტი და დაბეჭდეთ მათი რაოდენობა

numbers=[15,4,23,42,10,7]
count=0
for num in range(0,6):
    if numbers[num] >=10:
        count=count+1
print(count)


#6) შექმენით სია names = ["Luka", "Giorgi", "Nika", "Ana", "Mari"], მომხმარებელს შემოატანინეთ თავისი სახელი, დაადეკლარირეთ ცვლადი name_found რომლის საწყისი მნიშვნელობა იქნება False, for ციკლისა და პირობითი განცხადების საშუალებით შეამოწმეთ არის თუ არა მომხმარებლის სახელი სიაში, თუ არის შეცვალეთ name_found ცვლადის მნიშვნელობა True-ით, საბოლოოდ თუ სახელი მოიძებნა დაბეჭდეთ "Welcome", წინააღმდეგ შემთხვევაში "Name not found"

names=["luka","giorgi","nika","ana","mari"]
user=input("enter your name:")
name_found=False
for i in range(0,5):
    if names[i] ==user:
        name_found=True
if name_found == True:
        print("welcome")
else:
    print("name not found")
print(names)
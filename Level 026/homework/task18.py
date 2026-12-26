#19) შექმენით ფუნქცია რომელიც არგუმენტად მიიღებს რიცხვს და დააბრუნებს მის ფაქტორიალს. n რიცხვის ფაქტოირალი არის ყველა მთელი დადებითი რიცხვის ნამრავლი 1-იდან n-ის ჩათვლით

def number(num):
    factorial=1
    for i in range(1, num + 1):
        factorial *= i
    return factorial
print(number(4))
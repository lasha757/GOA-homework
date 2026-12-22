#5) შექმენით ფუნქცია count_greater(nums, limit), რომელსაც გადაეცემა რიცხვების სია და ერთი დამატებითი რიცხვი. დაითვალეთ, რამდენი ელემენტია სიაში limit-ზე მეტი. გამოიყენეთ def, for და if

def count_greater(nums, limit):
    count=0
    for i in nums:
        if i > limit:
            count+=1
    print(count)
number=[24,55,66,23,12,32,88,1]
limit=40
count_greater(number,limit)
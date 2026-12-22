#3) შექმენით ფუნქცია count_even(nums), რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა დაითვალოს, რამდენი ლუწი რიცხვია სიაში და დაბეჭდოს რაოდენობა. გამოიყენეთ def, for და if

def count_even(nums):
    count=0
    for i in nums:
        if i %2 == 0:
            count +=1
    print(count)
numbers=[1,3,5,6,2,7,8,9,10,11,23,22,34]
count_even(numbers)
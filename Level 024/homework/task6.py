#7) შექმენით ფუნქცია find_largest(nums), რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა იპოვოს და დაბეჭდოს სიაში ყველაზე დიდი რიცხვი. არ გამოიყენოთ ჩაშენებული max() ფუნქცია. გამოიყენეთ def, for და if

def find_largest(nums):
    largest=nums[0]
    for i in nums:
        if i > largest:
            largest = i
    print(largest)
number=[12,21,31,14,99,100,1]
find_largest(number)
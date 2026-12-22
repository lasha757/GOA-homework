#4) შექმენით ფუნქცია count_positive(nums), რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა დაითვალოს დადებითი რიცხვების რაოდენობა და დაბეჭდოს შედეგი. გამოიყენეთ def, for და if


def count_positive(nums):
    count=0
    for i in nums:
        if i > 0:
            count += 1
    print(count)
numbers = [ 0, 12, 3 , 4, 5]
count_positive(numbers)
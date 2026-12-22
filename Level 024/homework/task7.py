#8) შექმენით ფუნქცია get_average(nums), რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა გამოთვალოს ამ რიცხვების საშუალო არითმეტიკული და დაბეჭდოს შედეგი. გამოიყენეთ def, sum() და len()

def get_average(nums):
    average=sum(nums) / len(nums)
    print(average)
num=[1,14,15,20,22,44,45]
get_average(num)

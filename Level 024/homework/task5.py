#6) შექმენით ფუნქცია count_occurrences(nums, target), რომელსაც გადაეცემა სია და საძიებელი რიცხვი. ფუნქციამ უნდა დაითვალოს, რამდენჯერ გვხვდება ეს რიცხვი სიაში. გამოიყენეთ def, for და if

def count_occurrences(nums,target):
    count=0
    for i in nums:
        if i == target:
            count+=1
    print(count)
numbers = [5, 2, 8, 5, 1, 5, 9]
target = 5
count_occurrences(numbers, target)
#10) მოცემული სიაა: ["georgia", "aRMENIA", "greeCE"]. ყველა ელემენტს ჯერ გაუკეთეთ lower, შემდეგ capitalize და დაბეჭდეთ

words=["georgia","aRMENIA","greeCE"]
for i in words:
    lower_word = i.lower()
    print(lower_word.capitalize())
#2) მოხმარებელს კითხეთ წინადადება, შემდეგ ჩააწერინეთ ის ასოები რომლის დათვლაც სურს. ამის შემდეგ კი ორმარგი ციკლის მეშვეობით ჯერ განიხილეთ წინადადება და წინადადები თითოეული ასო რომ შეადაროთ ყოველ დასათათვლელ ასოს გამოიყენეთ ორმაგი ციკლით

sentence=input("write a sentence:")
letters_to_count=input("enter letters thath u want to count in sentence:")
letters_count=0
for symbol in sentence:
    for letter in letters_to_count:
        if symbol == letter:
            letters_count += 1
print(f"letters count {letters_count}")

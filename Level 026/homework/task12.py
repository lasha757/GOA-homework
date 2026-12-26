#13) შექმენით სტრინგი და შემოიტანეთ საძიებელი სიტყვა input-ით. თუ სიტყვა მოიძებნება find-ით, დაბეჭდეთ პოზიცია, სხვა შემთხვევაში კი დაბეჭდეთ word not found

word="lasha"
user_word=input("enter word:")
position = word.find(user_word)
if position != -1:
    print(position)
else:
    print("word not found")
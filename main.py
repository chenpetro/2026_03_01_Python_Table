# # text = input("Enter some text: ")
# # words = text.split()
# # print(f"Number of words: {len(words)}")


# # print("Space:", " ".join(words))
# # print("Comma:", ",".join(words))

# #######2

# print("-" * 100)
# number = "№"
# product = "product"
# amount = "amount"
# kost = "kost"
# print(f"|{number:^3}|{product:<40}|{amount:>10}|{kost:>10}|")
# print("-" * 100)

# number = "1"
# product = "orange"
# amount = "6"
# kost = "150"  
# print(f"|{number:^3}|{product:<40}|{amount:>10}|{kost:>10}|")
# print("-" * 100)


# number = "2"
# product = "lemon"
# amount = "8"
# kost = "90"  
# print(f"|{number:^3}|{product:<40}|{amount:>10}|{kost:>10}|")
# print("-" * 100)


# number = "3"
# product = "potato"
# amount = "123"
# kost = "445"  
# print(f"|{number:^3}|{product:<40}|{amount:>10}|{kost:>10}|")
# print("-" * 100)


# sold = "685"
# print(f"|{' Total':<55}|{'':<0}{sold:>10}|")
# print("-" * 100)

#######3

print("-" * 100)
number = "№"
product = "product"
amount = "amount"
kost = "kost"
print(f"|{number:^3}|{product:<40}|{amount:>10}|{kost:>10}|")
print("-" * 100)

number_list = ["1", "2", "3"]
product_list = ["orange", "lemon", "potato"]
amount_list = ["6", "8", "123"]
kost_list = ["150", "90", "445"]
for number, product, amount, kost in zip(number_list, product_list, amount_list, kost_list):
    print(f"|{number:^3}|{product:<40}|{amount:>10}|{kost:>10}|")
    print("-" * 100)
    

sold = "685"
print(f"|{' Total':<55}|{'':<0}{sold:>10}|")
print("-" * 100)
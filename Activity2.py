Amount = int(input("Enter the amount for withdrawal"))
note_1= Amount//100
note_2= (Amount%100)//50
note_3= ((Amount%100)%50)//10
print("no. of 100 rupee notes",note_1)
print("no. of 50 rupee notes",note_2)
print("no. of 10 rupees notes",note_3)

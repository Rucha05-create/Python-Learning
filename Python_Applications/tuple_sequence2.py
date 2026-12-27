Data = (10,20,30,40)
print(Data)

Data[0] = 11 #TypeError data is immutable
Data[1] = 21 #TypeError data is immutable

Data.append(50) #AttributeError data is immutable
print(Data)
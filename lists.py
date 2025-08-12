my_list = []
my_list.append(10)
my_list.append(20)
my_list.append(30)      
my_list.append(40)

my_list[1] = 15

List_2 = [50, 60, 70]

my_list.extend(List_2)

my_list.pop()

my_list.sort()
print(my_list)

position = my_list.index(30)
print(f"Position of 30 in the list: {position}")



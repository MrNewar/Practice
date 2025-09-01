# with open("student.txt","r") as f:
#     datas = f.readlines()
#                             #Strip ley unnecessary spaces,lines etc hatauxa
# datas = datas[1:]
# output = []

# for data in datas:
#     name,mark1,mark2 = data.strip().split(",")
#     mark1,mark2 = int(mark1),int(mark2)
#     percentage = ((mark1+mark2)/200)*100
#     output.append((name,percentage))

# with open("output.txt","w") as outfile:
#     outfile.write("student,percentage\n")
#     for name, percentage in output:
#         outfile.write(f"{name},{percentage:2f}\n")
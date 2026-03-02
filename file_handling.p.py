#write operation

f=open("write_operation.txt","w")
f.writelines(["santosh rabbani suraj akash safraj\n ","1 2 3 4 5 6"])
f.close()


#appen operation

f=open("write_operation.txt","a")
f.writelines(["\nsantosh rabbani suraj akash safraj\n ","1 2 3 4 5 6"])
f.close()



 # read operation

 
f=open("write_operation.txt","r")
print(f.read())
#print(a)
#list=f.readlines()    # it covert data into list

#print(list)
f.close()

import pickle
#l=[1,13,33,44,55]
file=open("dump_file.txt","rb")
#pickle.dump(l,file)
#file.close()
a=pickle.load(file)
print(a)

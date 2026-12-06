f=open("poem.txt")
r=f.read()
if("razu" in r):
    print("the johnny is present in the content")
else:
    print("the johnny is not present in the content")
f.close() 
import os
word="donkey"
with open("poem.txt","r") as f:
    content=f.read()
    contentNew=content.replace(word,"#####")
    # print(contentNew)
    
    with open("poem.txt","w") as f:
        f.write(contentNew)
    # print(contentNew)
# os.remove("sss.txt")    
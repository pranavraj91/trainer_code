str="trainer code"
print("This is '"+str+"' code")
i= list(str)    # i = ["t","r","a","i","n","e","r"]
print(i)
# l=0


fstr=""
l=int(len(i))
print("Length of string :",l)

for ch in i:
    print("For each character :"+ch)
    # ch=ch+ str(l)
    ch = ch+f"{l}"
    print("Each character after modification: "+ch)
    fstr+=ch
    l-=1

print("Final String: "+fstr)

print("#"*20+"\n\n")


str="trainer code"
print("This is '"+str+"' code")
i= list(str.split(" "))    # i = ["t","r","a","i","n","e","r"]
print(i)
# l=0


fstr=""
l=int(len(i))
print("Length of string :",l)

for ch in i:
    print("For each character :"+ch)
    # ch=ch+ str(l)
    ch = ch+f"{l}"
    print("Each character after modification: "+ch)
    fstr+=ch
    l-=1

print("Final String: "+fstr)

print("#"*20+"\n\n")
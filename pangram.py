'''enter=input("enter the string: ")#
vowelsDict={
    "a":0,
    "e":0,
    "i":0,
    "o":0,
    "u":0
}
for i in enter:
    if i in vowelsDict:
        vowelsDict[i]+=1

print(vowelsDict)

# count the occurrence of each alphabet in the string entered by the user
sentence=input("enter the string - ")
charCount={}
for i in sentence:
    if i.isalpha():#
        if i in (charCount):
            charCount[i]+=1
        else:
            charCount[i]=1
print(charCount)

# find if the number entered by the user is a panagram or not?
numberStr=input("enter the number:")
numCount = {
    "0":0,
    "1":0,
    "2":0,
    "3":0,
    "4":0,
    "5":0,
    "6":0,
    "7":0,
    "8":0,
    "9":0,
}
for num in numberStr:
    if num in numCount:
        numCount[num]+=1
panagram=True
for count in numCount.values():
    if count==0:
        panagram=False
if panagram:
    print("entered number is a panagram")
else:
    print("entered number is not a panagram")'''


sentenceStr=input("enter the sentence:").lower()
sentenceCount={
    "a":0, "b":0,"c":0,"d":0,"e":0,"f":0,"g":0,"h":0,"i":0,"j":0,"k":0,"l":0,"m":0,"n":0,"o":0,"p":0,"q":0,"r":0,"s":0,"t":0,"u":0,"v":0,"w":0,"x":0,"y":0,"z":0,
}
for sent in sentenceStr:
    if sent in sentenceCount:
        sentenceCount[sent]+=1
panagram1=True
for count1 in sentenceCount.values():
    if count1==0:
        panagram1=False
if panagram1:
    print("entered string is a panagram")
else:
    print("entered string is not a panagram")
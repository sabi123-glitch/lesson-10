
string = input("enter a word ")
char = input("enter a single character")
i=0
count=0
while (i<len(string)):
    if (string[i]==char):
        count = count+1
    i = i+1
print("the nmber of times",char,"was in your word was",count)
 

 

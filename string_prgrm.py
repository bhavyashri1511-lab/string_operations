#remove vowels from string
s="Mysore"
a="aeiou"
for i in s:
    if i in a:
        pass 
    else:
        print(i,end="")
#ascii value of string and sum of ascii valuesdivisible by 4 and 5
b=0
for i in s:
    b+=ord(i)
if b%4==0 and b%5==0:
    print("Divisible by 4 and 5")
else:
    print("NA")

#reverse string 
s1="bangalore"
print(s1[::-1])
#palindrome
a1="java"
a1.lower()
if a1==a1[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
#count of vowels and consonants
j="aeiou"
p=0
for i in s:
    if i in j:
        p+=1
print(p)
q=0
for i in s:
    if i not in j:
        q+=1
print(q)
#non repeat characters
f="developer"
for i in f:
    if f.count(i)==1:
        print(i)
        break
#replace
s4="karnataka"
s4=s4.replace("a","@")
print(s4)
#upper and reverse
s5="learning"
s5=s5.upper()
print(s5[::-1])
#anagram
s6="listen"
s7="silent"
if sorted(s6)==sorted(s7):
    print("Anagram")    
else:
    print("Not Anagram")
#string to digits
z="abc123xyz456"
for i in z:
    if i.isdigit():
        print(i,end="")
#fequent character smallest lexicographically
s8="management"
max=0
result=""
for i in s8:
    count=0
    for j in s8:
        if i==j:
            count+=1
    if count>max:
        max=count 
        result=i
print(result)
#mississippi
s9="mississippi"
s9=set(s9)
print(s9)
#unique characters
s10="programing"
for i in s10:
    if s10.count(i)>1:
        print("unique characters are not present")
        break
else:
    print("unique characters are present")
#digit extraction
s11="abc123xyz456"
v=0
for i in s11:
    if i.isdigit():
        v+=int(i)
print(v)
#reverse words
s12="hello world python program "
s12=s12.split()
s12=s12[::-1]
s12=" ".join(s12)
print(s12)
#string is alphanumeric or not
s13="abc123"
if s13.isalnum():
    print("Alphanumeric")
else:
    print("Not Alphanumeric")
#replace spaces with underscore
s14="open to ai"
s14=s14.replace(" ","_")
print(s14)
#occurance of each character
s15="statistics"
s16=set(s15)
for i in s16:
    print(f"{i}:{s15.count(i)}")
#toggle the case
S17="AyrdAERT"
for i in S17:
    if i.isupper():
        print(i.lower(),end="")
    else:
        print(i.upper(),end="")
#start with vowel and end with consonant
s18="aabced"
s18=s18.lower()
if s18[0] in "aeiou" and s18[-1] not in "aeiou":
    print("Starts with vowel and ends with consonant")
else:
    print("Does not start with vowel and end with consonant")
#separete characters and digits
s19="leel456"
zs=""
zd=""
for i in s19:
    if i.isalpha():
        zs+=i
    elif i.isdigit():
        zd+=i
print("Characters:",zs) 
print("Digits:",zd)
#shift 2 positions in string in ascii value
s20="helloworld"
for i in s20:
    print(chr(ord(i)+2),end="")
#longest substring no repeating characters
s21="abcabb"
re=""
for i in s21:
    if i not in re:
        re+=i
    else:
        re=re[re.index(i)+1:]+i 
print(len(re))
#smallest and largest 
s22="welcometojava"
small=s22[:3]
large=s22[:3]
for i in range(len(s22)-2):
    sub=s22[i:i+3]
    if sub<small:
        small=sub 
    if sub>large:
        large=sub 
print(small)
print(large)
#all substring
s23="abc"
for i in range(len(s23)):
    for j in range(i+1,len(s23)+1):
        print(s23[i:j])
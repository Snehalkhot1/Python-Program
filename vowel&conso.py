s="Mathmetics"
s1=""
res="" 
rm=""
for i in s:
    if i not in s1:
        res=res+i
        s1+=i
    else:
        rm+=i
print(s)
print(res)
print(rm)
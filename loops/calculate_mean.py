i=0
sum=0
count=0
while i !='':
       i=input('please Enter a Number(left Blank to Calculate Mean):')
       if i=='':
              continue
       i=int(i)
       sum=sum+i
       count=count+1

print(sum/count)
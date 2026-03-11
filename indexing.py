Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
a="vijayawada"
a[0]+a[1]+a[2]
'vij'
a[0]+a[1]+a[2]+a[3]+a[4]
'vijay'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'vijaya'
b="i am in class"
b[8]+b[9]+b[10]+b[11]+b[12]
'class'
b[2]+b[3]
'am'
b[5]+b[6]
'in'
b[1]+b[4]+b[7]
'   '
a="simple is better than complex"
a[10]+a[11]+a[12]+a[13]+a[14]+a[15]
'better'
a[22]+a[23]+a[24]+a[25]+a[26]+a[27]+a[28]
'complex'
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'simple'
>>> b="i am learning python"
>>> b[5]+b[6]+b[7]+b[8]+b[9]+b[10]+b[11]+b[12]
'learning'
>>> b[14]+b[15]+b[16]+b[17]+b[18]+b[19]
'python'
>>> a="i love python"
>>> a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'python'
>>> a[-11]+a[-10]+a[-9]+a[-8]
'love'
>>> a[-13]
'i'
>>> b="vijayawada is a royal city"
>>> b[-10]+b[-9]+b[-8]+b[-7]+b[-6]
'royal'
>>> b[-4]+b[-3]+b[-2]+b[-1]
'city'
>>> b[-15]+b[-14]
'is'
>>> a="vizag is a city of destiny"
>>> a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'destiny'
>>> a[-15]+a[-14]+a[-13]+a[-12]
'city'
>>> a[-26]+a[-25]+a[-24]+a[-23]+a[-22]
'vizag'

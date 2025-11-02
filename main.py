from random import random
from math import floor
import decimal
import time

count = 0
viewcounta = 1
viewcountb = 1
succes = 0

f = open("index.html",'a')
f.write('<head><meta charset="UTF-8"></head><h1 style="text-align:center; font-size:39px">수학수행평가는너무즐거워깔깔</h1>')
f.close()

for count in range(1, 10**100):
    rand = floor(random()*1000)

    if rand == 139 or rand == 939 or rand == 123 or rand == 987:
        succes = succes + 1

    if count == (10**viewcounta)*(viewcountb/10):
        f = open("index.html",'a')
        f.write(str(time.asctime())+" 시도 횟수: "+str(format(count, ","))+" 성공 횟수: "+str(format(succes, ","))+" 성공률: "+str(format((decimal.Decimal(succes)/decimal.Decimal(count))*100,'.8f'))+"%"
            +" 오차율: "+str(format((abs(decimal.Decimal(str(0.004))*count-succes))/(decimal.Decimal(str(0.004))*count)*100,'.8'))+"%"+"<br>")
        f.close()

        if viewcountb == 9:
            viewcountb = 1
            viewcounta = viewcounta + 1
        else:
            viewcountb = viewcountb + 1
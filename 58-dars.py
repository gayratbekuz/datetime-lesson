from datetime import  date

sana = date.today() # 2026-05-07
sana_ixtiyoriy = date(2009,6,27)
farq = sana - sana_ixtiyoriy

print(farq)
from datetime import date

sana = date.today()

print(sana)
print(sana.day)
print(sana.month)
print(sana.year)

from datetime import time

vaqt = time(15, 10, 30, 500000)

print(vaqt)
print(vaqt.hour)
print(vaqt.minute)
print(vaqt.second)
print(vaqt.microsecond)




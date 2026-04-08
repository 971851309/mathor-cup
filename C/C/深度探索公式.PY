#matplotlib显示中文代码⬇⬇⬇⬇
from matplotlib import rcParams
rcParams['font.family'] = 'simhei'
#matplotlib显示中文代码⬆⬆⬆⬆
import pandas as pd



#构建公式

#h为深度，x为厚度
#h =( x*(40*10**6))/((1-x)*1500)


a = []
b = []

#同比缩小#单位毫米#x*10000
for x in range(1,300,1):
	if x == 10000:
		break
	else:
		h =((x*(4000))/((10000-x)*1.05))
		a.append(x/100)
		b.append(h)	
		print('h:',h,'x:',x)
	



#print(a)#厚度
#print(b)#深度



import matplotlib.pyplot as plt
import numpy as np

# 二、画折线图与线段
plt.figure()
plt.plot(a,b)
plt.xlabel('x轴为外壳厚度，单位为cm')
plt.ylabel('y轴为深度，单位为m')
plt.legend()
#plt.show()
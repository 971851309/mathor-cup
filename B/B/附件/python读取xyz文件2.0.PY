import numpy as np
import matplotlib.pylab as plt
from mpl_toolkits.mplot3d import Axes3D  #输出三维点必须要导入此包，否则会 Error：3d
#a,x,y,z = np.loadtxt('./Au20_OPT_1000/1.xyz').T  #读取点云xyz文件






neg_data = np.genfromtxt('./Au20_OPT_1000/1.xyz',encoding='utf-8', dtype='U75', delimiter=',')
print(neg_data)                      #测试一下，看看能不能输出我们想要的x，y，z
 


import numpy as np
import matplotlib.pylab as plt
from mpl_toolkits.mplot3d import Axes3D  #输出三维点必须要导入此包，否则会 Error：3d
 
x,y,z = np.loadtxt('./Au20_OPT_1000/1.xyz').T  #读取点云xyz文件
print(x,y,z)                      #测试一下，看看能不能输出我们想要的x，y，z
 
fig = plt.figure()
ax = fig.gca(projection='3d')
ax.set_xlim(-0.5, 0.5)
ax.set_ylim(-0.5, 0.5)
ax.set_zlim(-0.5, 0.5)
for i in range(len(x)):
    ax.scatter(x[i], y[i], z[i],s=10, c='#000000', depthshade=True,marker='.')
ax.axis('off')
ax.view_init(azim=92, elev=101) #设置初始三维点云摄像机视角角度
plt.show()
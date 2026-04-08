import math
s=48.26#一个服务器机箱的尺寸，单位为：cm
for i in range(1,3):
    s*=i
    a=s/2
    g1=math.sqrt(50**2-a**2)
    g2=g1*2
    L1=1200
    print("放置一个机箱后剩余圆截面的高度尺寸为{}".format(g2))
    W=4.45
    L=52.5
    for j in range(100):
        if g2<4.45:
            break
        g2-=W
    print("圆柱体集装箱圆截面可放置的服务器机箱的数量为{}个".format(j*i))
    for k in range(100):
        if L1<52.5:
            break
        L1-=L
    print("横向尺寸可放置的服务器机箱的数量为{}个".format(k))
    print("海底数据中心集装箱散热总可以放{}个服务器\n".format(j*i*k))

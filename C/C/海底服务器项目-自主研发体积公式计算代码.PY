import math
s=48.26
for i in range(1,3):
    s*=i
    a=s/2
    g1=math.sqrt(50**2-a**2)
    g2=g1*2
    L1=1200
    print(g2)
    W=4.45
    L=52.5
    for j in range(100):
        if g2<4.45:
            break
        g2-=W
    print(a,g1,W,j)
    for k in range(100):
        if L1<52.5:
            break
        L1-=L
    print(k)
    print("海底数据中心集装箱散热总可以放{}个服务器".format(j*k))

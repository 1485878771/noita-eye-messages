from geom import *
from matplotlib import font_manager as fm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
fm.fontManager.addfont(font)
plt.rcParams.update({'font.family':fm.FontProperties(fname=font).get_name(),'text.color':'#142f43','axes.unicode_minus':False})
fig=plt.figure(figsize=(10,7.6),facecolor='#f9f8f3')
fig.text(.065,.91,'东五的终点离一号门有多近？',fontsize=22,weight='bold')
fig.text(.065,.853,'种子 1944   /   第一东平行世界   /   逐行读取 342 只眼睛，每只保持 1 帧',fontsize=13)
p=F['E5',0,1]+[39472,7744]
ax=fig.add_axes([.066,.18,.47,.59])
ax.set_xlim(39375,39985);ax.set_ylim(7785,7145);ax.axis('off');ax.set_aspect('equal')
ax.add_patch(Rectangle((39424,7168),512,512,facecolor='#e4ebed',edgecolor='#89a2ad',lw=1.2,ls='--'))
for i,(x,y) in enumerate([(137,382),(125,257),(127,131),(358,389),(372,280),(366,134)]):
 tx=x+39424;ty=y+7168
 ax.add_patch(Rectangle((tx-15,ty-15),30,30,fc='#147e72' if not i else '#7f98a5',alpha=.95))
 ax.text(tx+28,ty+7,str(i+1)+' 号门',fontsize=11)
ax.text(39442,7209,'快速旅行室所在区块',fontsize=12)
for a in [ax]:
 a.plot(*p.T,lw=2.3,color='#d5582a');a.scatter(*p[0],color='#183e61',s=40,zorder=4);a.scatter(*p[-1],color='#d5582a',s=35,zorder=4)
ax.text(39505,7753,'东五起点   (39472, 7744)',fontsize=10.7)
ax2=fig.add_axes([.61,.34,.30,.37]);ax2.set_xlim(-20,20);ax2.set_ylim(20,-20);ax2.axis('off');ax2.set_aspect('equal')
ax2.add_patch(Rectangle((-15,-15),30,30,fc='#d6ebe5',ec='#147e72',lw=1.5))
ax2.scatter(0,0,color='#147e72',s=45);ax2.text(0,-3,'一号门中心',ha='center',fontsize=11)
ax2.plot(*(p-[39561,7550]).T,color='#d5582a',lw=2)
ax2.scatter(*(p[-1]-[39561,7550]),color='#d5582a',s=55,zorder=4)
ax2.text(-12,9,'轨迹终点',fontsize=11,color='#ad3c16')
ax2.set_title('一号门判定框放大图',fontsize=13)
fig.text(.76,.285,'中心坐标   (39561, 7550)',fontsize=11.5,ha='center')
fig.text(.76,.227,'终点向右 12.48、向下 7.28 像素',fontsize=11.5,ha='center')
fig.text(.065,.08,'虚线框仅表示区块边界。模拟使用眼文定位点，从静止开始，不含墙体、挖掘或实机触发检测。',fontsize=11,color='#476173')
fig.savefig('Eyes-14.png',dpi=155)

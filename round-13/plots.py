import numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.backends.backend_pdf import PdfPages
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
fm.fontManager.addfont(font)
plt.rcParams.update({'font.family':fm.FontProperties(fname=font).get_name(),'text.color':'#112f47','axes.unicode_minus':False,'pdf.fonttype':3})
cm=LinearSegmentedColormap.from_list('time',['#1473ac','#00978b','#e48e29','#cb422d'])
def path(ax,p,lw=1.6):
 lines=LineCollection(np.stack([p[:-1],p[1:]],axis=1),cmap=cm,linewidths=lw,capstyle='round')
 lines.set_array(np.linspace(0,1,len(p)-1));ax.add_collection(lines)
 ax.autoscale();ax.set_aspect('equal');ax.invert_yaxis()
 ax.scatter(*p[0],s=48,color='white',edgecolor='#1473ac',zorder=5,lw=2)
 ax.scatter(*p[-1],s=45,color='#cb422d',edgecolor='white',zorder=6,lw=1)
 ax.axis('off')
p=np.array(open("paths.txt").read().split()[3:],float).reshape(-1,2)
fig=plt.figure(figsize=(10,7.8),facecolor='#f7f8f4')
fig.text(.06,.92,'东三的完赛路线',fontsize=23,weight='bold')
fig.text(.06,.862,'按行从左往右读，每只眼睛保持 29 帧。颜色随时间从蓝变红。',fontsize=13)
ax=fig.add_axes([.04,.18,.92,.64]);path(ax,p,1.25)
ax.set_xlim(-5,380);ax.set_ylim(385,118)
for x,y,txt,tx,ty in [(167,352,'出生点',131,380),(267,326,'起终点',314,364),(235,168,'检查点 1',225,133),(65,238,'检查点 2',25,181)]:
 ax.annotate(txt,(x,y),(tx,ty),ha='center',fontsize=12,arrowprops=dict(arrowstyle='-',color='#44637a'),bbox=dict(facecolor='#f7f8f4',edgecolor='none',pad=1.2))
fig.text(.06,.117,'首次过线   13.2 秒     →     检查点 1   34.1 秒     →     检查点 2   48.5 秒     →     再次过线   79.3 秒',fontsize=12)
fig.text(.06,.052,'离线物理近似模拟    /    计时圈约 66.2 秒    /    时间从小车开始执行指令算起    /    图中省略墙体',fontsize=10,color='#496579')
fig.savefig('Karl-Lap.png',dpi=155); plt.close(fig)
paths={}
for l in open('free.txt'):
 a,b,c,*r=l.split();paths.setdefault((int(b),int(c)),[]).append((a,np.array(r,float).reshape(-1,2)))
with PdfPages('Karl-Atlas.pdf') as pdf:
 for (m,h),series in paths.items():
  fig,axs=plt.subplots(3,3,figsize=(9,10),facecolor='#f7f8f4')
  fig.subplots_adjust(top=.815,bottom=.09,wspace=.14,hspace=.31,left=.055,right=.945)
  fig.text(.06,.93,'九组眼文的无墙轨迹',fontsize=22,weight='bold')
  fig.text(.06,.885,['逐行','蛇形逐行','逐列','三联符'][m]+'读取    /    每只眼睛保持 '+str(h)+' 帧    /    蓝圈起点，红点终点    /    各图独立等比缩放',fontsize=12)
  for ax,(k,p) in zip(axs.flat,series):
   path(ax,p);ax.margins(.11)
   ax.set_title(('东' if k[0]=='E' else '西')+k[1],loc='left',fontsize=12)
  fig.text(.06,.035,'正视时松开推进，保留惯性。采样点为每条指令结束时的位置。',fontsize=10,color='#496579')
  pdf.savefig(fig)
  if m==0 and h==6: fig.savefig('Karl-Free.png',dpi=132)
  plt.close(fig)

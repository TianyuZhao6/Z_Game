from pathlib import Path
import json,math,random,re
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor,Color
D=Path('tmp/pdfs/nsreview')
target=Path('output/pdf/NeuroSurvivor-Resonance.pdf')
for k,f in zip(['r','b','s','z','zb'],['segoeui.ttf','segoeuib.ttf','georgia.ttf','msyh.ttc','msyhbd.ttc']):
 pm.registerFont(TTFont(k,'C:/Windows/Fonts/'+f,subfontIndex=0))
meta=json.loads((D/'catalog.json').read_text())
def read(n):
 return [l.split('|') for l in (D/(n+'.txt')).read_text('utf8').splitlines()]
props,routes,more=map(read,['props','routes','more'])
keys=['']+[r[0] for r in props]
assert set(meta)==set(keys[1:]) and len(props)==27
def info(i):return meta[keys[int(i)]]
tags='ballistic turret shield status economy summoner lucky'.split()
cn=dict(zip(tags,'弹道 炮塔 护盾 异常 经济 召唤 幸运'.split()))
colors=dict(zip(tags,'FF915F 5FDCFF 6EAAFF 78E191 FFD76E CD96FF FF78B9'.split()))
ice='9FECFF';pale='EFF5FF';sub='B2C4DC';dim='889FBE';bg='091023';dark='070F20';gold='FFD76E'
w,h=1060,664
c=canvas.Canvas(str(target),pagesize=(w,h))
c.setTitle('NeuroSurvivor  /  Neural Resonance B     神经共鸣')
def col(v,a=1):
 rgb=HexColor('#'+v);return Color(rgb.red,rgb.green,rgb.blue,alpha=a)
def box(x,y,W,H,fill,r=0,edge=None,a=1,l=1):
 c.setFillColor(col(fill,a));c.setLineWidth(l)
 if edge:c.setStrokeColor(col(edge))
 c.roundRect(x,h-y-H,W,H,r,fill=1,stroke=bool(edge))
def dot(x,y,r,f,a=1,edge=None,l=.8):
 c.setFillColor(col(f,a));c.setLineWidth(l)
 if edge:c.setStrokeColor(col(edge))
 c.circle(x,h-y,r,fill=1,stroke=bool(edge))
def glow(x,y,r,f,a=.14):
 for k in range(1,19):dot(x,y,k*r/18,f,a/9*(1-k/22))
def path(p,f,l=1,a=1,fill=None):
 c.setStrokeColor(col(f,a));c.setLineWidth(l);c.setLineCap(1)
 P=c.beginPath();P.moveTo(p[0],h-p[1])
 if len(p)==8:P.curveTo(*[i if j%2==0 else h-i for j,i in enumerate(p[2:])])
 else:
  for i in range(2,len(p),2): P.lineTo(p[i],h-p[i+1])
 if fill:c.setFillColor(col(fill))
 c.drawPath(P,stroke=1,fill=bool(fill))
def diamond(x,y,r,f,fill=None):
 path([x,y-r,x+r,y,x,y+r,x-r,y,x,y-r],f,.9,1,fill)
def text(x,y,t,n=13,f=pale,font='r',align='l',limit=None):
 t=str(t)
 if re.search('[\u3000-\u9fff\uff00-\uffef]',t):font='zb' if font in ['zb','b'] else 'z'
 if limit:n=min(n,n*limit/max(1,pm.stringWidth(t,font,n)))
 c.setFillColor(col(f));c.setFont(font,n)
 {'c':c.drawCentredString,'l':c.drawString,'r':c.drawRightString}[align](x,h-y,t)
def para(x,y,t,width,n=13,f=pale,ld=18,font='r',maxlines=10):
 zh=bool(re.search('[\u4e00-\u9fff]',t))
 if zh:font='z' if font!='b' else 'zb'
 parts=re.findall(r'[a-zA-Z0-9./%+]+|.',t) if zh else t.split(' ')
 line='';lines=[]
 for v in parts:
  new=line+('' if zh or not line else ' ')+v
  if pm.stringWidth(new,font,n)>width and v not in '。！、，：':
   lines.append(line);line=v.strip()
  else:line=new
 if line:lines.append(line)
 if len(lines)>maxlines:print('overflow',c.getPageNumber(),len(lines),t[:60])
 for j,l in enumerate(lines):text(x,y+ld*j,l,n,f,font)
 return y+ld*len(lines)
def icon(i,x,y,size):
 if i==27:return
 c.saveState();c.setFillAlpha(1)
 if i==16:
  clip=c.beginPath();clip.circle(x,h-y,size*.49);c.clipPath(clip,stroke=0)
 c.drawImage(str(D/(keys[i]+'.png')),x-size/2,h-y-size/2,size,size,mask='auto',preserveAspectRatio=True)
 c.restoreState()
def center(x,y,t,n=13,f=pale,font='b',lim=None):text(x,y,t,n,f,font,'c',lim)
def root(X,Y,R):
 glow(X,Y,R*2,'45BAFF',.52)
 for k in [1.38,1.12,.83,.54,.28]:dot(X,Y,R*k,'133851',.34,ice if k==.83 else '4484B4',1)
 for s,t in [(0,1),(1,0),(-1,0),(0,-1)]:diamond(X+s*R*1.14,Y+t*R*1.14,R*.18,ice,'102D58')
 glow(X,Y,R*.86,ice,.7);dot(X,Y,R*.33,'E7FDFF')
def new():
 box(0,0,w,h,bg);glow(240,150,470,'293885',.23)
def tree(zh):
 new();random.seed(93)
 def L(e,z):return z if zh else e
 for i in range(450):
  x=random.randrange(18,692);y=random.randrange(84,595)
  dot(x,y,random.uniform(.2,1.15),'B1E1FF',random.uniform(.06,.4))
 glow(360,470,260,'284F95',.28)
 for k in [72,78,164,237,242,325]:
  c.setStrokeColor(col('568EC0',.15));c.setLineWidth(.5)
  c.arc(360-k,h-513-k,360+k,h-513+k,0,180)
 text(32,28,L('NEUROSURVIVOR     /     SHOP      +      08','神经幸存者     /     商店      +      第 08 关'),10,ice,'b')
 text(31,63,L('Neural Resonance','神经共鸣'),29,pale,'s')
 for x,v,sel in [(384,L('Current run','本局构筑'),1),(518,L('Archive','共鸣图鉴'),0)]:
  center(x,49,v,14,ice if sel else sub)
  if sel:path([x-52,65,x+52,65],ice,2)
 box(728,22,126,40,'171E31',20);box(866,22,162,40,'13283E',20)
 dot(751,42,8,gold);diamond(750.9,42,4,'8F511F','C8802F');diamond(890,42,9,ice,'428ECA')
 text(770,47,L('84  Coins','84  金币'),14,gold,'b');text(910,47,L('03  Shards','03  神经碎片'),14,ice,'b')
 path([32,81,1028,81],'324059')
 lines=[('lucky',81,405,[],0),('economy',122,271,[20],1),('turret',228,166,[6],1),('ballistic',360,123,[1,2],2),('shield',492,166,[13],1),('summoner',598,271,[16],1),('status',639,405,[],0)]
 for j,(tag,x,y,items,state) in enumerate(lines):
  f=colors[tag];side=1 if x>=360 else -1;xx=360+(j-3)*5
  q=[xx,507,xx+side*44,390+abs(j-3)*42,x-side*14,y+194,x,y+35]
  if j==3:q=[360,507,337,404,380,355,360,262]
  def stem(q,weight=1):
   for l,a in [(17,.035),(9,.08),(4,.25),(1.7,.94)]:
    path(q,f,l*weight,a*(1 if state else .54))
  stem(q)
  for m in range(2):
   v=(-1)**m
   path([q[0],q[1],q[2]+v*39,q[3]-5,q[4]-v*41,q[5],q[6],q[7]],f,.68,.42)
  for m in range(6):
   t=.22+m*.112;u=1-t
   X,Y=[u**3*q[l]+3*u*u*t*q[l+2]+3*u*t*t*q[l+4]+t**3*q[l+6] for l in [0,1]]
   v=(-1)**m
   a=X+v*random.randint(12,34);b=Y-random.randrange(13,42)
   path([X,Y,X+v*4,Y-19,a,b+10,a,b],f,.65,.57)
   dot(a,b,1.65,f,.73);dot(X,Y,2.4,f,.92)
   if m%2:glow(X,Y,13,f,.39)
  if j==3:
   for a in [-1,1]:
    stem([360,263,360,242,360+a*32,255,360+a*32,215])
    stem([360+a*32,215,360+a*32,181,360,192,360,163],.7)
   glow(x,158,76,f,.24);diamond(x,158,16,f,'422439');diamond(x,158,8,f,f)
  for m,i in enumerate(items):
   a=x if len(items)==1 else x+(-32 if not m else 32)
   b=y+51 if j!=3 else 215
   glow(a,b,45,f,.35);dot(a,b,24,'0D1831',1,f,1.4);icon(i,a,b,36)
  if not items:diamond(x,y+48,11,f,'111A33');center(x,y+52,'?',11,f)
  box(x-51,y-18,102,26,f,13,a=.16);center(x,y,L(tag.title(),cn[tag]),13,f)
 box(287,279,146,54,'161A30',12,'754B46')
 center(360,302,L('Chain Reaction','连锁反应'),16,'FFC6A7')
 center(360,322,L('READY   /   2 SHARDS','可激活   /   2 枚碎片'),10,gold)
 root(360,515,29)
 center(360,581,L('06  RELICS     /     01  READY','06 件遗物     /     01 项可激活'),11,ice)
 box(713,102,315,491,'101D35',14,'304568')
 text(737,133,L('BALLISTIC     /     I','弹道     /     基础共鸣'),11,'FFAB81','b')
 text(737,171,L('Chain Reaction','连锁反应'),26,pale,'s')
 for n,i in enumerate([1,2]):
  y=211+n*44;dot(756,y,18,'252039');icon(i,756,y,31)
  text(785,y+5,info(i)[zh],13,pale,'b');text(1002,y+5,'2 / 2',13,'8CF1CD','b','r')
 path([737,288,1003,288],'344767')
 para(737,316,L(routes[0][6],routes[0][7]),265,13.4,pale,19,maxlines=6)
 box(736,440,269,45,'192942',7);diamond(755,462,7,dim)
 text(773,467,L('Ascension  /  Hidden','升华  /  尚未发现'),12,sub,'b')
 box(736,504,269,45,'A1E8FC',7)
 center(870,532,L('Activate for 2 Shards','消耗 2 枚碎片激活'),15,dark)
 center(870,574,L('Balance after activation     3  >  1','激活后剩余     3  >  1'),11,sub,'r')
 path([32,610,1028,610],'324059')
 for i,label in enumerate([L('Unseen','未知'),L('Clue','线索'),L('Ready','可激活'),L('Active','已激活'),L('Dormant','休眠')]):
  X=43+i*119
  if i in (0,2):diamond(X,636,6,dim if i==0 else gold,gold if i else None)
  else:dot(X,636,5,ice if i==3 else bg,1,dim if i==4 else ice,1.5)
  if i==4:path([X-5,641,X+5,631],dim,1.4)
  text(X+14,640,label,12,sub)
 text(1028,640,L('DESIGN B     /     SHOP PREVIEW      ·      EN','设计 B     /     商店预览      ·      简体中文'),10,dim,'b','r')
 c.showPage()
tree(False);tree(True)
def head(group,E,Z):
 new()
 text(36,30,'NEUROSURVIVOR     /     '+group,10.3,ice,'b')
 text(35,70,E,30,pale,'s')
 text(1024,67,Z,21,sub,'b','r')
 path([36,89,1024,89],'33425F')
def end(label='PROPOSAL     /     设计提案'):
 path([36,618,1024,618],'344464')
 text(36,642,'NEURAL RESONANCE     /     B',10,dim,'b')
 center(530,642,label,10,ice)
 text(1024,642,'%02d'%c.getPageNumber(),12,pale,'b','r')
 c.showPage()
def duo(y,e,z):
 para(38,y,e,473,12.6,sub,17,maxlines=3)
 para(539,y,z,484,12.4,sub,18,maxlines=3)
def tagslabel(i):
 return '   +   '.join(t.title()+' '+cn[t] for t in info(i)[4])
head('01     /     TRADER     ·     CONCEPT','Read the path before the price','商店中的流派线索')
for j,i in enumerate([2,11,16,23]):
 x=36+j*250;M=info(i);f=colors[M[4][0]]
 box(x,109,236,243,'101B31',11,'344865');box(x,109,236,180,f,11,a=.105)
 box(x,109,236,34,f,9);box(x,133,236,10,f)
 text(x+13,132,M[4][0].upper()+'  /  '+cn[M[4][0]],12,dark,'b')
 if len(M[4])>1:
  s=M[4][1];box(x+131,114,99,23,'151B31',6);center(x+180,130,'+ '+s.title()+' '+cn[s],10.8,colors[s])
 if j==0:
  text(x+16,169,'RICOCHET SCOPE   /   弹射瞄镜',11.6,pale,'b')
  para(x+16,195,'One extra bounce toward a nearby enemy. Works on walls and enemies.',205,12.3,pale,16,maxlines=3)
  para(x+16,241,'额外弹射一次。击中墙壁或敌人后，转向附近敌人。',205,12.2,sub,16,maxlines=2)
  center(x+118,282,'A signal may return.',12.7,f,'s')
  center(x+118,300,'有些信号会折返。',12.1,f)
 else:
  glow(x+118,208,83,f,.27);icon(i,x+118,208,91)
  center(x+118,278,M[0],16,pale,'b',212);center(x+118,299,M[1],13,sub,'r')
 box(x+13,312,129,28,'202D47',14);center(x+77,331,str(M[2])+'   Coins  /  金币',12,gold)
 box(x+149,312,75,28,'243956',14);center(x+186,331,'Lock  锁定',11,ice)
duo(380,'Illustration at base prices. Fill the header with the primary path color and name. Show a second tag as its own badge. A path is a category, never a promise of a recipe.','示例采用基础价格。主流派用整条色带和名称，副流派用独立标签。颜色只表明道具所属流派，不透露隐藏配方。')
duo(440,'The first card shows its reverse. Hover or focus to flip in place. Keep the price and lock available outside the flip. Keep all four offer slots, locked offers, rerolls and owned items.','第一张展示背面。鼠标悬停或键盘聚焦时原地翻面，价格与锁定操作固定在翻面区域外。保留四个商品位、锁定、刷新与已购列表。')
duo(500,'Open Resonance from the shop to spend Shards. In a paused fight, inspect the same tree without spending. Move between nodes with arrows or the mouse. Confirm explicitly and use Back to cancel.','商店内可打开共鸣树并花费碎片。战斗暂停时可查看，不能消费。方向键或鼠标选择节点，确认后才扣费，返回可取消。')
duo(560,'Select a branch to expand every owned item and its rank. Shared items stay on one branch with a second badge. Highlight matching links only after the recipe is known.','选择分支展开本局道具与等级。跨流派道具只显示一次并附副标签，配方已知后再高亮对应连线。')
end()
head('02     /     DISCOVERY     ·     CONCEPT','What the player learns','部分探索与碎片消费')
states=[
('01','Unseen   /   未知','No pieces. Read the item normally. The Archive shows an unnamed silhouette.','未持有相关道具。只显示基础说明，图鉴保留无名剪影。'),
('02','Clue   /   线索','Own Pierce alone. “A shot that changes course can bind two lives.” No missing icon.','仅有穿透弹。“改变方向的一发子弹，能把两个敌人的命运连在一起。”不显示缺失图标。'),
('03','Revealed   /   已揭示','Pierce 2/2 and Ricochet 1/2. Preview the full effect and 2-Shard price. Buy one more Ricochet rank.','穿透弹 2/2，弹射瞄镜 1/2。预览完整效果与 2 枚碎片费用。弹射瞄镜还差一级。'),
('04','Ready   /   可激活','Both 2/2. With 1 Shard, show “Need 1 more”. With 3, confirm spending 2 to leave 1. No automatic purchase.','两件均达 2/2。仅有 1 枚时提示“还差 1 枚”。持有 3 枚时，确认扣 2 枚，剩余 1 枚。不自动购买。'),
('05','Active   /   已激活','Record the pair. Show only the next clue. “Even a broken signal can travel.” No third ingredient yet.','永久记录基础配方。只提示“信号碎了，仍有回响。”暂时隐藏第三件道具。'),
('06','Ascend   /   升华','Once all conditions hold, show the full upgrade and extra 3-Shard cost. Save the upgrade in the Archive only after payment.','全部达标后揭示升华配方、效果与额外 3 枚碎片费用。确认购买后才永久记入图鉴。'),
('07','Dormant   /   休眠','Keep paid effects through the run. Explain a missing condition, such as “Renew Wanted Poster”. Restore it without charging again.','本局保留已购效果。注明休眠原因，如“请续签悬赏令”。条件恢复后免费唤醒。')]
for j,(num,label,E,Z) in enumerate(states):
 y=103+56*j
 if j%2==0:box(35,y,989,53,'14223B',6)
 text(47,y+31,num,11,ice,'b');text(78,y+32,label,13,pale,'b')
 para(222,y+19,E,380,11.9,sub,14.7,maxlines=3);para(620,y+20,Z,388,12,pale,16,maxlines=3)
duo(520,'Proposed drop rate is one reachable Shard per stage, including bosses. Touch it before leaving. No magnet, debt, interest, exchange or credit for existing objective gems.','建议每关在可达空地放置 1 枚碎片，含首领关。离场前亲自接触才获得。磁石、债务和利息均不影响碎片，不可兑换，原有目标宝石另计。')
duo(578,'Continue restores the run. A fresh run keeps only paid recipe knowledge. With five Shards, choose one ascension or two pairs and save one.','续玩恢复本局状态。新局只继承已付费的配方知识。5 枚碎片可走一条升华路线，也可激活两对并留 1 枚。')
end()
sets=[
(1,5,'Bullets and Blast','弹道与爆破','A 40-damage shot that kills an enemy with 10 HP yields 4 damage per fragment if the split triggers. Blast has its own upgrade.','一发 40 伤害的子弹击杀剩 10 血的敌人，若触发破片，每枚只造成 4 点伤害。爆破单独升级。'),
(6,11,'Turrets and status effects','炮塔与异常','Neither turret inherits piercing or bounce counts. Fixed shots currently count as player shots for several effects. Keep this difference visible until it is reviewed.','两种炮塔都不继承穿透和弹射次数。目前固定炮塔的子弹按玩家射击触发部分特效。应先确认是否保留该差异。'),
(12,15,'Shields and Dash','护盾与冲刺','At rank 5, normal Bone regeneration grants 10 plating. Losing the last Carapace point erases its visible rank. Buying a shell and still having shield HP are distinct conditions.','五级骨甲每次正常生成 10 点。甲壳盾值耗尽时显示等级消失。“本局买过甲壳”和“仍有甲壳盾值”是两个条件。'),
(16,19,'Summons and support','召唤与辅助','Eidolon has 80/95/120/145/175/220 HP and 10/11/14/17/20/24 damage. Rank 6 adds a 40-charge Procession and a separate eye beam. Up to three companions can be equipped.','幻灵生命为 80/95/120/145/175/220，伤害为 10/11/14/17/20/24。六级解锁 40 点充能的暗影巡游与独立瞳光射线。最多同时出战三名伙伴。'),
(20,23,'Income and contracts','收益与悬赏','A Bandit carrying 20 returns 20 and pays a 50 bounty. The proposed Predator bonus adds only 6 more. Buying multiple posters extends time but still pays one bounty.','盗贼携带 20 金币时，返还 20 并支付 50 悬赏。提案中的掠食经济额外只给 6 枚。购买多张悬赏令延长期限，仍然只结算一次。'),
(24,27,'Risk and shop services','风险与商店服务','Interim loan payments take 25/30/35% up to 50/80/110. With 100 coins and 96 due, a rank 1 Lockbox protects 25. Only 75 can be paid, leaving a 21 shortfall at maturity.','中途还款按 25/30/35% 扣款，上限 50/80/110。持有 100 金币，到期应还 96，一级保险箱保留 25，最多还 75，仍差 21，触发违约。')]
for first,last,E,Z,ex,zx in sets:
 head('03     /     LIVE SHOP     ·     %02d - %02d'%(first,last),E,Z)
 text(38,111,'ITEM     /     道具',10,dim,'b')
 text(283,111,'BASE PRICE   ·   RANK CAP     /     基价与上限',10,dim,'b')
 text(675,111,'CURRENT DESKTOP EFFECT     /     当前桌面版效果',10,dim,'b')
 step=405/(last-first+1)
 for idx in range(first,last+1):
  k,e,z=props[idx-1];m=info(idx);y=121+(idx-first)*step;mid=y+step*.5
  f=colors[m[4][0]] if m[4] else dim
  box(35,y,990,step-4,'111E36' if idx%2 else '14243F',6)
  box(35,y+6,3,step-16,f,1)
  if idx==27:center(68,mid,'R',18,ice)
  else:icon(idx,67,mid-2,40)
  text(95,mid-12,m[0],13.8,pale,'b','l',179);text(95,mid+5,m[1],12.1,f,'b')
  text(95,mid+20,tagslabel(idx) or 'Service  服务',9.8,sub,'r','l',176)
  text(284,mid-6,('0*' if idx==26 else str(m[2]))+'    /    '+(str(m[3]) if m[3] else ('-' if idx==27 else 'No cap')),12.3,gold,'b')
  text(284,mid+12,'实收 1' if idx==26 else '服务' if idx==27 else '可重复' if m[3]==None else '金币 / 等级',10,sub)
  para(375,y+14+(step-67)*.32,e,306,11.15,pale,13.65,maxlines=4)
  para(694,y+16+(step-67)*.32,z,314,11.55,sub,14.35,maxlines=4)
 duo(546,ex,zx)
 text(38,601,'* Loan lists at 0 and costs 1. Other prices vary by stage, holdings and discounts.     /     黑市借贷基价 0，实际收取 1。其他价格随关卡、持有量和折扣变化。',11,ice)
 end('CURRENT DESKTOP     /     现有机制')
def parts(field,lang):
 out=[]
 for s in field.split():
  i,r=s.split(':')
  if i=='@':out.append(['3 claims since I','激活后完成 3 次悬赏'][lang]);continue
  out.append(info(i)[lang]+' '+{'valid':['(valid)','有效期内'],'buy':['(bought)','本局买过']}.get(r,['Lv'+r,r+' 级'])[lang])
 return '  +  '.join(out)
for j in range(0,12,4):
 head('04     /     PROPOSED BUILDS     ·     '+('FIRST PASS' if j<8 else 'SECOND PASS'),['Link targets or control space','Leave a trap or hunt for coins','Keep armor or share it'][j//4],['连接敌人，或封锁路线','设伏，或追猎盗贼','强化自身，或保护幻灵'][j//4])
 for i in range(j,j+4):
  tag,E,Z,req,cl,cz,ex,zx=routes[i];f=colors[tag];y=103+(i-j)*126
  box(36,y,988,120,'112038',8)
  box(36,y+6,4,108,f,1)
  text(51,y+22,['I    /    2','II   /   +3'][i%2],12.5,ice,'b')
  text(118,y+22,E,16,f,'b');text(542,y+22,Z,15.2,f,'b')
  text(58,y+42,'Shards',10,dim);text(61,y+57,'碎片',10,dim)
  for n,s in enumerate(req.split()):
   idx=s.split(':')[0]
   if idx!='@':icon(int(idx),60+(n%2)*26,y+75+(n//2)*24,23)
  for lang,a in enumerate([118,542]):
   tw=404 if lang==0 else 464
   text(a,y+43,parts(req,lang),11.7,pale,'b','l',tw)
   para(a,y+59,[ex,zx][lang],tw,11.45 if not lang else 11.8,sub,13.25,maxlines=4)
   text(a,y+114,['Clue    /    '+cl,'线索    /    '+cz][lang],10.8,f,'r','l',tw)
 end('II REQUIRES PAID I     /     先激活基础共鸣，再额外支付 3 枚碎片升华')
for j in [0,6]:
 head('05     /     ALTERNATIVES     ·     DESIGN ONLY','Other branches to explore' if not j else 'Companions and movement','候选分支' if not j else '伙伴与移动')
 for i in range(j,min(len(more),j+6)):
  E,Z,ids,ex,zx=more[i];y=108+(i-j)*78
  box(36,y,988,72,'122038',8)
  f=colors[info(ids.split()[0])[4][0]]
  text(50,y+25,E,14,f,'b');text(50,y+49,Z,13,sub,'b')
  for n,idx in enumerate(ids.split()):icon(int(idx),218+n*40,y+36,34)
  text(335,y+21,' + '.join(info(a)[0] for a in ids.split()),12.3,pale,'b')
  text(1009,y+21,' + '.join(info(a)[1] for a in ids.split()),12.2,pale,'b','r')
  text(335,y+42,ex,12.1,sub,'r','l',674);text(335,y+60,zx,12,sub)
 if j:duo(530,'The last three suggestions bring Sunwing, Tideveil, Soul Link, Slipstream and Solar Lens into the tree. Together these options cover all 26 props. Reroll stays a service.','最后三项把曦羽、潮幕、灵魂链接、逐风和日耀透镜接入共鸣树。全部路线合计覆盖 26 件道具。刷新仍为商店服务。')
 end('CANDIDATES ONLY    /    候选方案，等级与消耗待定')
head('06     /     AUDIO DIRECTION     ·     01:20','Five regions, five boss voices','五张地图与五种首领声线')
duo(115,'00:00   Start and Home share Neural Bloom. Each 15s chapter below plays 5s of existing field music, then 10s of new boss music. Listen for two synthetic calls per fight.','00:00   开始页与主页共用 Neural Bloom。以下每段 15 秒，先听 5 秒现有地图音乐，再听 10 秒新首领配乐。每段战斗含两次合成拟声。')
for j,(a,b,r,z,n,zn,ex,zx) in enumerate([
('00:05','00:10','Sinking Archive','沉没档案馆','Memory Devourer','记忆吞噬者','Low, uneven drums. A short snarl rises as the red lane locks. Cut the voice before the 0.82s rush and leave recovery quiet.','低鼓错拍。红色冲撞路径锁定时短吼上扬，在 0.82 秒冲撞前收声，恢复期留白。'),
('00:20','00:25','Fractured Depths','破碎深渊','Mistweaver','织雾者','Glass plucks answer a breathy two-pitch call. Light the pools on the inhale. Three taps follow the volleys, away from the safe lanes.','玻璃拨音回应双音气声。吸气时点亮雾池，三次轻击对应三轮齐射，安全通道保持清晰。'),
('00:35','00:40','Vital Mycelium','生息菌境','Rootbound King','缚根之王','Wooden knocks and a chest growl lead into staggered roots. Add a lower answer when side roots appear at half health.','木质敲击和胸腔低吼引出错位根刺。半血后侧翼根刺出现时，加一声低沉回应。'),
('00:50','00:55','Neural Tides','神经潮汐','Vesper','暮星','A reed phrase bends into a rising serpent call. At half health, drop into the armored Leviathan register. A widening pool warns of the breach for 1.18s.','簧管滑向潮蛇长吟。半血变身为重甲巨兽，声线下沉。水圈扩张 1.18 秒后破水。'),
('01:05','01:10','Membrane Sanctum','灵膜圣所','Archon of the Last Hour','终时执政官','High chimes and a split-vowel choir. Hold the chord through the 1.05s warning. Keep the two openings clear when the hour strikes.','高钟与双声部吟唱。预警和弦持续 1.05 秒，时钟落击时保留两条清晰出口。')]):
 y=167+j*75;box(36,y,988,69,'122038',7)
 text(48,y+22,a+'    '+r,12.6,sub,'b');text(48,y+42,b+'    '+n,13.1,ice,'b');text(48,y+59,z+'   /   '+zn,10.8,pale)
 para(280,y+19,ex,348,11.8,pale,14.2,maxlines=4);para(647,y+20,zx,356,11.9,sub,16,maxlines=3)
duo(562,'Field accents in order are Wind, Forest, Fire, Stone and no extra layer. In play, let the die choose the accent. Keep the existing warning audible above the voice and duck the score on attack.','试听依次叠加风、林、火、山，第五段只听地图主题。实际游戏由骰子决定领域声部。攻击时降低伴奏，让原有警示音始终清晰。')
end('AUDIO SKETCH     /     配乐与拟声试听')

c.save()

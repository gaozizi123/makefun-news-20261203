#!/usr/bin/env python3
"""v4: 2026-12-03 content in the new hybrid layout (deep-blue masthead band,
3 heroes + 8 region lead cards in 4 cols, fuller text, bottom 27 + Also Today).
Images: whole-image fit, no cropping (letterbox on cream)."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(D, "scenes")
W = H = 1024
NAVY=(16,32,64); CREAM=(250,247,240); PAPER=(255,255,255); YELLOW=(250,205,60)
GREY=(95,95,95); INK=(25,25,25); ACC=(196,52,44)
SERIF_B="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
MAST="/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
def F(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),CREAM); dr=ImageDraw.Draw(img)
def wrap(text,font,maxw):
    words,lines,cur=text.split(),[],""
    for wd in words:
        t=(cur+" "+wd).strip()
        if dr.textlength(t,font=font)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=wd
    if cur: lines.append(cur)
    return lines
def fit_whole(path,bw,bh):
    """Crop-to-fill: image fills the whole box, center-cropped."""
    pic=Image.open(path).convert("RGB")
    scale=max(bw/pic.width,bh/pic.height)
    pic=pic.resize((round(pic.width*scale),round(pic.height*scale)),Image.LANCZOS)
    x0=(pic.width-bw)//2; y0=(pic.height-bh)//2
    return pic.crop((x0,y0,x0+bw,y0+bh))


def badge_num(x,y,n):
    dr.ellipse([x,y,x+20,y+20],fill=ACC,outline=(255,255,255),width=2)
    t=str(n); w=dr.textlength(t,font=F(SANS_B,11))
    dr.text((x+10-w/2,y+3),t,font=F(SANS_B,11),fill=(255,255,255))
def tag_red(x,y,text):
    w=dr.textlength(text,font=F(SANS_B,10))+10
    dr.rectangle([x-w,y,x,y+15],fill=ACC)
    dr.text((x-w+5,y+2),text,font=F(SANS_B,10),fill=(255,255,255))
def status_tag(x,y,text):
    col=(30,120,60) if text=="CONFIRMED" else (140,110,20)
    w=dr.textlength(text,font=F(SANS_B,8))+8
    dr.rectangle([x-w,y,x,y+12],fill=col)
    dr.text((x-w+4,y+1),text,font=F(SANS_B,8),fill=(255,255,255))

dr.rectangle([6,6,W-7,H-7],outline=NAVY,width=3)
dr.rectangle([13,13,W-14,H-14],outline=NAVY,width=1)
IX0,IX1=22,W-22
dr.rectangle([IX0,20,IX1,115],fill=NAVY)
dr.rectangle([IX0,20,IX1,22],fill=YELLOW)
dr.text((IX0+14,32),"The World Today",font=F(MAST,54),fill=(255,255,255))
dr.text((IX0+16,92),"ALL THE DAY'S NEWS IN ONE IMAGE",font=F(SANS_B,11.5),fill=YELLOW)
for i,(txt,fnt,col) in enumerate([("THURSDAY",F(SANS_B,18),(255,255,255)),("3 DECEMBER 2026",F(SANS_B,18),(255,255,255)),("38 stories · 10 regions · No. 337",F(SANS,12),YELLOW)]):
    w=dr.textlength(txt,font=fnt); dr.text((IX1-14-w,38+i*22),txt,font=fnt,fill=col)
dr.rectangle([IX0,112,IX1,115],fill=YELLOW)
dr.rectangle([IX0,117,IX1,140],fill=YELLOW)
nt="TODAY IN NUMBERS:  25 killed in Ukraine  ·  +2.05°C Nov heat  ·  oil $95+  ·  5,366 Nepal toll  ·  65-65 NZ  ·  33% India quota"
dr.text((IX0+12,121),nt,font=F(SANS_B,13),fill=NAVY)

HEROES=[
 ("Russia strikes kill 25 in Ukraine","Russian missiles and drones hit cities across Ukraine overnight; Kyiv officials say 25 people were killed and a German embassy building was damaged.","scene-ukraine.png","KYIV"),
 ("Xi and Kim deepen ties","Kim Jong Un's state visit to China ended with pledges of closer ties; Seoul says Beijing gave no nod to North Korean nuclear weapons.","scene-xikim.png","BEIJING"),
 ("Record El Niño, Nov heat +2.05°C","November was the hottest on record at 2.05°C above pre-industrial levels; the WMO says this El Niño is the strongest since 1950 and may run into 2027.","scene-elnino.png","GENEVA"),
]
HY,HH=144,182; HW=(IX1-IX0-20)//3
HERO_SRC=["Reuters · AP · BBC","Xinhua · Yonhap","WMO · Reuters"]
HERO_TAG=["25 KILLED","STATE VISIT","+2.05°C"]
HERO_ST=["REPORTED","CONFIRMED","CONFIRMED"]
for i,(head,intro,fn,place) in enumerate(HEROES):
    x=IX0+i*(HW+10)
    dr.rectangle([x,HY,x+HW,HY+HH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_whole(os.path.join(SC,fn),HW-4,88),(x+2,HY+2))
    badge_num(x+HW-26,HY+4,i+1); tag_red(x+HW-4,HY+71,HERO_TAG[i])
    dr.rectangle([x+2,HY+90,x+HW-2,HY+93],fill=ACC)
    cy=HY+97; dr.text((x+8,cy),place,font=F(SANS_B,10),fill=ACC); cy+=14
    for line in wrap(head,F(SERIF_B,16),HW-16)[:2]:
        dr.text((x+8,cy),line,font=F(SERIF_B,16),fill=INK); cy+=19
    for line in wrap(intro,F(SANS,10),HW-16)[:5]:
        dr.text((x+8,cy),line,font=F(SANS,10),fill=GREY); cy+=12
    dr.text((x+8,HY+HH-13),HERO_SRC[i],font=F(SANS,8),fill=GREY)
    status_tag(x+HW-6,HY+HH-14,HERO_ST[i])

LEADS=[
 ("NORTH AMERICA","Warren Buffett dies at 96","The Oracle of Omaha has died at 96, Berkshire Hathaway said. Succession is now in focus as markets mark the end of an era for the investor who built a $1tn empire from Omaha.","scene-buffett.png"),
 ("EUROPE","Denmark–France nuclear plan","Frederiksen met Macron in Paris to advance a joint nuclear energy plan, officials say. The talks deepen Franco-Danish energy ties as Europe races to secure power supplies.","scene-nuclear.png"),
 ("MIDDLE EAST","Houthi debris hits Riyadh, 4 hurt","Missile shrapnel fell on the Saudi capital; officials say four people were hurt. Debris scattered over the city after air defences intercepted the incoming missile.","scene-houthi.png"),
 ("UK","UK petrol falls record 16p","UK petrol prices fell a record 16p in a month, the biggest monthly drop on record, easing costs for drivers.","scene-ukpetrol.png"),
 ("EAST ASIA","Nvidia lawyer contradicts Huang","US lawmakers say Nvidia's lawyer contradicted CEO Jensen Huang on China chip exports in testimony this week, sharpening scrutiny of the firm's China sales.","scene-nvidia.png"),
 ("CHINA","China forms chemicals giant","China has formed a new state chemicals giant focused on advanced materials, Xinhua says, consolidating state assets.","scene-chemplant.png"),
 ("SOUTH ASIA","India passes delimitation bill","Parliament passed the bill with a 33% women's quota; the electoral map is frozen to 2051, officials say. The package redraws how seats are shared across states.","scene-india.png"),
 ("AFRICA","UN: famine flashing red in Horn","The UN warns of famine in Somalia and the Sudans, with a $2.8bn funding gap. Drought is deepening as aid agencies say millions face acute hunger.","scene-famine.png"),
 ("SOUTH AMERICA","Lula presses Mercosur unity","Brazil's Lula says the bloc must negotiate jointly as one, pressing for a united Mercosur stance ahead of trade talks with outside partners.","scene-mercosur.png"),
 ("OCEANIA","NZ election deadlocked 65–65","130 seats split evenly; recounts have been sought as coalition talks wait on the final count. Neither bloc can govern alone on current numbers.","scene-nzelection.png"),
]
CY0=HY+HH+8; CW=(IX1-IX0-40)//5; CH=196; GAP=8
LEAD_SRC=["AP · Reuters","Reuters · AFP","Reuters · AP","BBC · Reuters","Reuters · Bloomberg","Xinhua","The Hindu · PTI","UN · Africanews","EFE · Reuters","RNZ · ABC"]
LEAD_TAG=["AGE 96","JOINT PLAN","4 HURT","-16P","CHIP ROW","NEW SOE","33% QUOTA","$2.8BN GAP","1 BLOC","65-65"]
LEAD_ST=["CONFIRMED","REPORTED","REPORTED","CONFIRMED","REPORTED","CONFIRMED","CONFIRMED","REPORTED","REPORTED","CONFIRMED"]
for idx,(region,head,intro,fn) in enumerate(LEADS):
    col,row=idx%5,idx//5; x=IX0+col*(CW+10); y=CY0+row*(CH+GAP)
    dr.rectangle([x,y,x+CW,y+CH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_whole(os.path.join(SC,fn),CW-4,102),(x+2,y+2))
    badge_num(x+CW-26,y+4,idx+4); tag_red(x+CW-4,y+85,LEAD_TAG[idx])
    tw=dr.textlength(region,font=F(SANS_B,8.5))+12
    dr.rectangle([x+2,y+2,x+2+tw,y+16],fill=NAVY)
    dr.text((x+8,y+4),region,font=F(SANS_B,8.5),fill=(255,255,255))
    dr.rectangle([x+2,y+104,x+CW-2,y+106],fill=ACC)
    cy=y+111
    for line in wrap(head,F(SERIF_B,12.5),CW-14)[:2]:
        dr.text((x+7,cy),line,font=F(SERIF_B,12.5),fill=INK); cy+=15
    for line in wrap(intro,F(SANS,9),CW-14)[:5]:
        dr.text((x+7,cy),line,font=F(SANS,9),fill=GREY); cy+=11
    dr.text((x+7,y+CH-12),LEAD_SRC[idx],font=F(SANS,7.5),fill=GREY)
    status_tag(x+CW-5,y+CH-13,LEAD_ST[idx])

BY=CY0+2*(CH+GAP)+2
dr.rectangle([IX0,BY,IX1,BY+22],fill=NAVY)
dr.text((IX0+10,BY+3),"THE REST OF THE DAY — BY REGION",font=F(SANS_B,13),fill=YELLOW)
t="25 more stories"; dr.text((IX1-10-dr.textlength(t,font=F(SANS,11)),BY+5),t,font=F(SANS,11),fill=(255,255,255))
COLS=[
 [("NORTH AMERICA",None),("Supreme Court split on AR-15 bans","AP"),("Fort Hood killer fights execution","Hasan"),("Senate passes Epstein files bill","victims"),("California storm floods, 1 dead","rain"),("Trump clears Syria for US aid","reports"),("EUROPE",None),("Norway ousts Nobel Peace chair","BBC"),("Serbia oil firm seeks US waiver","NIS"),("Rubio: Ukraine war could spread","warns")],
 [("MIDDLE EAST",None),("Eisenkot nears Israeli government","reports"),("Oil above $95 on Hormuz clashes","Brent"),("UN: Israel may have committed crimes","UN says"),("JAPAN & KOREA",None),("Seoul: no China nod to nuke North","Seoul"),("S. Korea upholds first lady jail","5 years"),("Tokyo rejects China provocation claim","both say"),("Yen near 160 as US–Japan talks loom","Reuters")],
 [("SOUTH ASIA",None),("India GDP grows 7.9% in Q2","industry"),("Nepal flood toll rises to 5,366","August"),("India reactor first criticality","700 MW"),("AFRICA",None),("Hakimi African Player of Year","CAF"),("Nigeria passes 66tn naira budget","2026"),("Migrant boat capsizes off Mauritania","IOM"),("S. AMERICA / OCEANIA",None),("Brazil economy shrinks 0.4% in Q3","IBGE"),("El Niño floods swamp Peru, Ecuador","emergency"),("Queensland quake 5.3 off Mackay","no damage"),("NZ hedgehog treks record 4km","HH7")],
]
MAPW=252
dr.rectangle([IX0,BY+28,IX0+MAPW,BY+28+150],fill=PAPER,outline=NAVY,width=2)
img.paste(fit_whole(os.path.join(SC,"worldmap.png"),MAPW-4,118),(IX0+2,BY+30))
for (rx,ry,cnt) in [(0.17,0.30,"6"),(0.30,0.60,"3"),(0.47,0.26,"5"),(0.53,0.52,"4"),(0.58,0.36,"4"),(0.67,0.40,"4"),(0.77,0.34,"6"),(0.86,0.66,"3")]:
    px=IX0+2+int(rx*(MAPW-4)); py=BY+30+int(ry*118)
    dr.ellipse([px-7,py-7,px+7,py+7],fill=ACC,outline=(255,255,255),width=1)
    w=dr.textlength(cnt,font=F(SANS_B,9)); dr.text((px-w/2,py-5),cnt,font=F(SANS_B,9),fill=(255,255,255))
dr.text((IX0+8,BY+28+120),"STORIES BY REGION",font=F(SANS_B,9),fill=NAVY)
dr.text((IX0+8,BY+28+132),"NA 6 · EU 5 · ME 4 · EA 6 · SA 4",font=F(SANS,8),fill=GREY)
dr.text((IX0+8,BY+28+142),"AF 4 · SAm 3 · OC 3 · +3 top = 38",font=F(SANS,8),fill=GREY)
LX0=IX0+MAPW+10
col_w=(IX1-LX0-20)//3
list_end=BY+28+150
for ci,col in enumerate(COLS):
    x=LX0+ci*(col_w+10); cy=BY+28
    for head,sub in col:
        if sub is None:
            dr.text((x,cy),head,font=F(SANS_B,9.5),fill=ACC); cy+=12
        else:
            dr.rectangle([x,cy+3,x+5,cy+8],fill=ACC)
            dr.text((x+9,cy),head,font=F(SERIF_B,10),fill=INK)
            w2=dr.textlength(head,font=F(SERIF_B,10))
            dr.text((x+13+w2,cy+1),"— "+sub,font=F(SANS,8.5),fill=GREY)
            cy+=12
    list_end=max(list_end,cy)

AY=list_end+3
dr.rectangle([IX0,AY,IX1,AY+40],fill=NAVY)
dr.text((IX0+10,AY+2),"ALSO TODAY",font=F(SANS_B,12),fill=YELLOW)
ALSO=["Europa Clipper flies past Earth","China launches space lab prototype","Pochettino: worst Man Utd start in 105 yrs","Gukesh draws game 7, trails Sindarov","40 elephants die in Kalahari desert","Kim calls for more nuclear launch ways"]
for i,line in enumerate(ALSO):
    cx=IX0+10+(i%3)*320; cy=AY+19+(i//3)*10
    dr.rectangle([cx,cy+3,cx+5,cy+8],fill=YELLOW)
    dr.text((cx+9,cy),line,font=F(SANS,9),fill=(255,255,255))

FY=H-46
dr.rectangle([IX0,FY,IX1,FY+24],fill=NAVY)
t1="EVERY STORY ABOVE HAPPENED ON THURSDAY 3 DECEMBER 2026"
dr.text(((W-dr.textlength(t1,font=F(SANS_B,12)))/2,FY+2),t1,font=F(SANS_B,12),fill=(255,255,255))
t2="Sources: Reuters · AP · AFP · BBC · Bloomberg · Kyodo · Yonhap · Xinhua · The Hindu · Al Jazeera · EFE · RNZ"
dr.text(((W-dr.textlength(t2,font=F(SANS,9)))/2,FY+15),t2,font=F(SANS,9),fill=YELLOW)

out=os.path.join(D,"entry-v5.png"); img.save(out,optimize=True)
thumb=img.copy(); thumb.thumbnail((300,300),Image.LANCZOS)
os.makedirs(os.path.join(D,"out"),exist_ok=True)
thumb.save(os.path.join(D,"out","v5-thumb300.png"),optimize=True)
print(out,os.path.getsize(out))

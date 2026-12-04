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

dr.rectangle([6,6,W-7,H-7],outline=NAVY,width=3)
dr.rectangle([13,13,W-14,H-14],outline=NAVY,width=1)
IX0,IX1=22,W-22
dr.rectangle([IX0,20,IX1,115],fill=NAVY)
dr.rectangle([IX0,20,IX1,22],fill=YELLOW)
dr.text((IX0+14,32),"The World Today",font=F(MAST,54),fill=(255,255,255))
dr.text((IX0+16,92),"ALL THE DAY'S NEWS IN ONE IMAGE",font=F(SANS_B,11.5),fill=YELLOW)
for i,(txt,fnt,col) in enumerate([("THURSDAY",F(SANS_B,18),(255,255,255)),("3 DECEMBER 2026",F(SANS_B,18),(255,255,255)),("38 stories · 8 regions · No. 337",F(SANS,12),YELLOW)]):
    w=dr.textlength(txt,font=fnt); dr.text((IX1-14-w,38+i*22),txt,font=fnt,fill=col)
dr.rectangle([IX0,112,IX1,115],fill=YELLOW)

HEROES=[
 ("Russia strikes kill 25 in Ukraine","Russian missiles and drones hit cities across Ukraine overnight; Kyiv officials say 25 people were killed and a German embassy building was damaged.","scene-ukraine.png","KYIV"),
 ("Xi and Kim deepen ties","Kim Jong Un's state visit to China ended with pledges of closer ties; Seoul says Beijing gave no nod to North Korean nuclear weapons.","scene-xikim.png","BEIJING"),
 ("Record El Niño, Nov heat +2.05°C","November was the hottest on record at 2.05°C above pre-industrial levels; the WMO says this El Niño is the strongest since 1950 and may run into 2027.","scene-elnino.png","GENEVA"),
]
HY,HH=122,192; HW=(IX1-IX0-20)//3
HERO_SRC=["Reuters · AP · BBC","Xinhua · Yonhap","WMO · Reuters"]
for i,(head,intro,fn,place) in enumerate(HEROES):
    x=IX0+i*(HW+10)
    dr.rectangle([x,HY,x+HW,HY+HH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_whole(os.path.join(SC,fn),HW-4,96),(x+2,HY+2))
    dr.rectangle([x+2,HY+98,x+HW-2,HY+101],fill=ACC)
    cy=HY+105; dr.text((x+8,cy),place,font=F(SANS_B,10),fill=ACC); cy+=14
    for line in wrap(head,F(SERIF_B,16),HW-16)[:2]:
        dr.text((x+8,cy),line,font=F(SERIF_B,16),fill=INK); cy+=19
    for line in wrap(intro,F(SANS,10),HW-16)[:5]:
        dr.text((x+8,cy),line,font=F(SANS,10),fill=GREY); cy+=12
    dr.text((x+8,HY+HH-13),HERO_SRC[i],font=F(SANS,8),fill=GREY)

LEADS=[
 ("NORTH AMERICA","Warren Buffett dies at 96","The Oracle of Omaha has died at 96, Berkshire Hathaway said. Succession is now in focus as markets mark the end of an era for the investor who built a $1tn empire from Omaha.","scene-buffett.png"),
 ("EUROPE","Denmark–France nuclear plan","Frederiksen met Macron in Paris to advance a joint nuclear energy plan, officials say. The talks deepen Franco-Danish energy ties as Europe races to secure power supplies.","scene-nuclear.png"),
 ("MIDDLE EAST","Houthi debris hits Riyadh, 4 hurt","Missile shrapnel fell on the Saudi capital; officials say four people were hurt. Debris scattered over the city after air defences intercepted the incoming missile.","scene-houthi.png"),
 ("EAST ASIA","Nvidia lawyer contradicts Huang","US lawmakers say Nvidia's lawyer contradicted CEO Jensen Huang on China chip exports in testimony this week, sharpening scrutiny of the firm's China sales.","scene-nvidia.png"),
 ("SOUTH ASIA","India passes delimitation bill","Parliament passed the bill with a 33% women's quota; the electoral map is frozen to 2051, officials say. The package redraws how seats are shared across states.","scene-india.png"),
 ("AFRICA","UN: famine flashing red in Horn","The UN warns of famine in Somalia and the Sudans, with a $2.8bn funding gap. Drought is deepening as aid agencies say millions face acute hunger.","scene-famine.png"),
 ("SOUTH AMERICA","Lula presses Mercosur unity","Brazil's Lula says the bloc must negotiate jointly as one, pressing for a united Mercosur stance ahead of trade talks with outside partners.","scene-mercosur.png"),
 ("OCEANIA","NZ election deadlocked 65–65","130 seats split evenly; recounts have been sought as coalition talks wait on the final count. Neither bloc can govern alone on current numbers.","scene-nzelection.png"),
]
CY0=HY+HH+10; CW=(IX1-IX0-30)//4; CH=204; GAP=8
LEAD_SRC=["AP · Reuters","Reuters · AFP","Reuters · AP","Reuters · Bloomberg","The Hindu · PTI","UN · Africanews","EFE · Reuters","RNZ · ABC"]
for idx,(region,head,intro,fn) in enumerate(LEADS):
    col,row=idx%4,idx//4; x=IX0+col*(CW+10); y=CY0+row*(CH+GAP)
    dr.rectangle([x,y,x+CW,y+CH],fill=PAPER,outline=NAVY,width=2)
    img.paste(fit_whole(os.path.join(SC,fn),CW-4,108),(x+2,y+2))
    tw=dr.textlength(region,font=F(SANS_B,8.5))+12
    dr.rectangle([x+2,y+2,x+2+tw,y+16],fill=NAVY)
    dr.text((x+8,y+4),region,font=F(SANS_B,8.5),fill=(255,255,255))
    dr.rectangle([x+2,y+110,x+CW-2,y+112],fill=ACC)
    cy=y+117
    for line in wrap(head,F(SERIF_B,13.5),CW-14)[:2]:
        dr.text((x+7,cy),line,font=F(SERIF_B,13.5),fill=INK); cy+=16
    for line in wrap(intro,F(SANS,9),CW-14)[:6]:
        dr.text((x+7,cy),line,font=F(SANS,9),fill=GREY); cy+=11
    dr.text((x+7,y+CH-12),LEAD_SRC[idx],font=F(SANS,7.5),fill=GREY)

BY=CY0+2*(CH+GAP)+2
dr.rectangle([IX0,BY,IX1,BY+22],fill=NAVY)
dr.text((IX0+10,BY+3),"THE REST OF THE DAY — BY REGION",font=F(SANS_B,13),fill=YELLOW)
t="27 more stories"; dr.text((IX1-10-dr.textlength(t,font=F(SANS,11)),BY+5),t,font=F(SANS,11),fill=(255,255,255))
COLS=[
 [("NORTH AMERICA",None),("Supreme Court split on AR-15 bans","AP"),("Fort Hood killer fights execution","Hasan"),("Senate passes Epstein files bill","victims"),("California storm floods, 1 dead","rain"),("Trump clears Syria for US aid","reports"),("EUROPE",None),("Norway ousts Nobel Peace chair","BBC"),("UK petrol falls record 16p","record"),("Serbia oil firm seeks US waiver","NIS"),("Rubio: Ukraine war could spread","warns")],
 [("MIDDLE EAST",None),("Eisenkot nears Israeli government","reports"),("Oil above $95 on Hormuz clashes","Brent"),("UN: Israel may have committed crimes","UN says"),("EAST ASIA",None),("Seoul: no China nod to nuke North","Seoul"),("S. Korea upholds first lady jail","5 years"),("China forms chemicals giant","Xinhua"),("Tokyo rejects China provocation claim","both say"),("Yen near 160 as US–Japan talks loom","Reuters")],
 [("SOUTH ASIA",None),("India GDP grows 7.9% in Q2","industry"),("Nepal flood toll rises to 5,366","August"),("India reactor first criticality","700 MW"),("AFRICA",None),("Hakimi African Player of Year","CAF"),("Nigeria passes 66tn naira budget","2026"),("Migrant boat capsizes off Mauritania","IOM"),("S. AMERICA / OCEANIA",None),("Brazil economy shrinks 0.4% in Q3","IBGE"),("El Niño floods swamp Peru, Ecuador","emergency"),("Queensland quake 5.3 off Mackay","no damage"),("NZ hedgehog treks record 4km","HH7")],
]
col_w=(IX1-IX0-20)//3
list_end=BY+28
for ci,col in enumerate(COLS):
    x=IX0+ci*(col_w+10); cy=BY+28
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

AY=list_end+4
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

out=os.path.join(D,"entry-v4.png"); img.save(out,optimize=True)
thumb=img.copy(); thumb.thumbnail((300,300),Image.LANCZOS)
os.makedirs(os.path.join(D,"out"),exist_ok=True)
thumb.save(os.path.join(D,"out","v4-thumb300.png"),optimize=True)
print(out,os.path.getsize(out))

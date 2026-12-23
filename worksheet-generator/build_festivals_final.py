#!/usr/bin/env python3
"""Weather and Seasons Change Our Day, Grade 1 Social Studies, final.
10-page mini-textbook + 5 practice + 2 Parent Guide, companion listings.
Same rainy market teaches change what we do / change the place side by side.
Michigan seasons. Footer every page. Review only."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.utils import ImageReader

BASE=os.path.dirname(os.path.abspath(__file__)); PAN=os.path.join(BASE,"panels")
OUT=os.path.join(BASE,"review-v7"); os.makedirs(OUT,exist_ok=True)
W,H=letter
TEAL=HexColor("#007C70"); INK=HexColor("#202A33"); NAVY=HexColor("#14365E")
MUTED=HexColor("#55606C"); GOLD=HexColor("#F4B63E"); CREAM=HexColor("#FFF8EA")
PALE=HexColor("#F2FAF8"); BORDER=HexColor("#B9D7D2"); GREY=HexColor("#6B7680")
SKY=HexColor("#EAF4FB"); WARM=HexColor("#FFF3DC")

def draw_logo(pdf,x,y):
    pdf.setFillColor(TEAL); pdf.circle(x+18,y+26,7,fill=1,stroke=0)
    pdf.setStrokeColor(TEAL); pdf.setLineWidth(2)
    pdf.line(x+18,y+18,x+18,y+4); pdf.line(x+18,y+14,x+6,y+5); pdf.line(x+18,y+14,x+30,y+5)
    pdf.setLineWidth(1.3); pdf.line(x+2,y+4,x+18,y); pdf.line(x+18,y,x+34,y+4)
    pdf.setFillColor(GOLD); pdf.circle(x+18,y+39,3.5,fill=1,stroke=0)
    pdf.setFillColor(TEAL); pdf.setFont("Helvetica-Bold",15); pdf.drawString(x+43,y+24,"LEARNING")
    pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold",9.5); pdf.drawString(x+43,y+10,"MADE SIMPLE")

FOOT="Learning Made Simple | simplelearningresources.com"
def footer(c,label):
    c.setFillColor(GREY); c.setFont("Helvetica",10); c.drawString(40,36,FOOT)
    pw=stringWidth("Learning Made Simple | ","Helvetica",10); dw=stringWidth("simplelearningresources.com","Helvetica",10)
    c.linkURL("https://simplelearningresources.com",(40+pw,33,40+pw+dw,48),relative=0)
    c.drawRightString(W-40,36,label)

def wrap(c,text,x,y,width,font="Helvetica",size=17,leading=23,color=INK,align="left"):
    c.setFont(font,size); c.setFillColor(color); lines=[]; cur=""
    for wd in text.split():
        t=(cur+" "+wd).strip()
        if stringWidth(t,font,size)<=width: cur=t
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    for ln in lines:
        if align=="center": c.drawCentredString(x+width/2,y,ln)
        else: c.drawString(x,y,ln)
        y-=leading
    return y

_cropcache={}
def _cropped(name,w,h):
    key=(name,round(w/h,2))
    if key in _cropcache: return _cropcache[key]
    from PIL import Image
    im=Image.open(os.path.join(PAN,name)); tw,th=w/h,1.0; iw,ih=im.size; ar=iw/ih
    if ar>tw:
        nw=int(ih*tw); x0=(iw-nw)//2; im=im.crop((x0,0,x0+nw,ih))
    else:
        nh=int(iw/tw); y0=max(0,(ih-nh)//3); im=im.crop((0,y0,iw,y0+nh))
    out=os.path.join(BASE,"panels",f"crop-{name[:-4]}-{key[1]}.jpg"); im.save(out,quality=88)
    _cropcache[key]=out; return out
def img(c,name,x,y,w,h):
    c.saveState(); p=c.beginPath(); p.roundRect(x,y,w,h,14); c.clipPath(p,stroke=0,fill=0)
    c.drawImage(ImageReader(_cropped(name,w,h)),x,y,w,h,mask='auto')
    c.restoreState(); c.setStrokeColor(BORDER); c.setLineWidth(1.5); c.roundRect(x,y,w,h,14,stroke=1,fill=0)

def chip(c,text,cx,y,fill=NAVY,size=13):
    c.setFont("Helvetica-Bold",size); w=stringWidth(text,"Helvetica-Bold",size)+26
    c.setFillColor(fill); c.roundRect(cx-w/2,y-11,w,26,13,stroke=0,fill=1)
    c.setFillColor(white); c.drawCentredString(cx,y-4,text)

def teach_head(c,title):
    c.setFillColor(TEAL); c.rect(0,H-14,W,14,stroke=0,fill=1)
    c.setFillColor(NAVY); c.setFont("Helvetica-Bold",27); c.drawString(48,H-62,title)
    c.setStrokeColor(GOLD); c.setLineWidth(3); c.line(48,H-74,150,H-74)

def practice_head(c,prefix,focus,sub,name_date=True):
    c.setFillColor(TEAL); c.rect(0,H-14,W,14,stroke=0,fill=1)
    draw_logo(c,42,H-72)
    c.setStrokeColor(BORDER); c.setLineWidth(1.5); c.line(196,H-30,196,H-76)
    c.setFillColor(TEAL); c.setFont("Helvetica-Bold",19); c.drawString(212,H-48,prefix)
    fs=26
    while stringWidth(focus,"Helvetica-Bold",fs)>352 and fs>15: fs-=1
    c.setFillColor(NAVY); c.setFont("Helvetica-Bold",fs); c.drawString(212,H-76,focus)
    c.setFillColor(MUTED); c.setFont("Helvetica",13.5); c.drawString(48,H-98,sub)
    c.setStrokeColor(TEAL); c.setLineWidth(2); c.line(48,H-108,W-48,H-108)
    if name_date:
        c.setFillColor(INK); c.setFont("Helvetica",12)
        c.drawString(48,H-128,"Name: ______________________"); c.drawString(380,H-128,"Date: ______________")

def two(c,a,b,la,lb,y=250,h=300):
    img(c,a,48,y,248,h); img(c,b,316,y,248,h)

def build_teach(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Festivals and Celebrations in Our Community")
    c.setFillColor(CREAM); c.rect(0,0,W,H,stroke=0,fill=1)
    c.setFillColor(TEAL); c.rect(0,H-14,W,14,stroke=0,fill=1); draw_logo(c,48,H-72)
    wrap(c,"Festivals and Celebrations",48,H-125,516,"Helvetica-Bold",34,40,NAVY,"center")
    wrap(c,"in Our Community",48,H-160,516,"Helvetica-Bold",34,40,NAVY,"center")
    img(c,"c2-br.jpg",98,285,416,300); chip(c,"neighbors celebrating",306,262)
    wrap(c,"Families in our community celebrate in different ways.",78,215,456,"Helvetica",17,24,INK,"center")
    footer(c,"1"); c.showPage()
    pages=[
     ("Celebrations in Our Community","A festival is a special celebration. In our community, neighbors celebrate different festivals. Some families gather for a meal. Some families light lamps. Some families give gifts. Learning about each festival helps us be kind neighbors.","c2-br.jpg","c1-br.jpg","a community celebration","greeting friends"),
     ("Eid al-Fitr","Eid al-Fitr is a Muslim festival. It marks the end of Ramadan, a month when many grown-ups fast during the day. In Amina's family, everyone wears their best clothes, visits grandparents, and shares sweets. Some families give gifts or money to children, and many families give food or money to people who need help.","c2-tl.jpg","c1-bl.jpg","Amina's family shares sweets","sharing with neighbors"),
     ("Diwali","Diwali is a festival of lights. Hindu, Jain, and Sikh communities observe Diwali, and different communities observe it for different reasons. In Priya's family, everyone lights small clay lamps called diyas and makes a colorful rangoli pattern. Some families share sweets and visit family and friends.","diwali-family.jpg","c1-tl.jpg","Priya's family lights diyas","lighting a diya"),
     ("Lunar New Year","Lunar New Year is celebrated by Chinese families and many other Asian communities. It begins a new year on the lunar calendar. In Mei's Chinese family, everyone gathers for a reunion meal, and grandparents give children red envelopes with lucky money inside. Some families watch a lion dance or hang red lanterns.","lunar-family.jpg","c1-tr.jpg","Mei's family reunion meal","a red envelope"),
     ("Christmas","Christians celebrate the birth of Jesus at Christmas. In Sofia's family, everyone decorates a tree together and hangs ornaments and lights. Some families also attend church, sing carols, or exchange gifts. Some families share a special meal with family and friends.","christmas-tree.jpg","christmas-carols.jpg","Sofia's family decorates a tree","singing carols"),
     ("Hanukkah","Hanukkah is a Jewish festival that lasts eight nights. Jewish families remember a time long ago when a small jar of oil for the Temple lamp burned for eight nights. In Noa's family, everyone lights the Hanukkah menorah together, one more candle each night. Some families play with a dreidel, eat latkes, and give small gifts.","hanukkah-menorah.jpg","hanukkah-dreidel.jpg","Noa's family lights the menorah","dreidel and latkes"),
    ]
    for idx,(title,body,a,b,la,lb) in enumerate(pages,2):
        teach_head(c,title); wrap(c,body,48,H-112,516)
        two(c,a,b,la,lb,y=245,h=285)
        footer(c,str(idx)); c.showPage()
    teach_head(c,"Same and Different")
    wrap(c,"Look at the two pictures. Tell or point to one way they are alike and one way they are different.",48,H-112,516)
    two(c,"diwali-family.jpg","lunar-family.jpg","Diwali","Lunar New Year",y=320,h=290)
    wrap(c,"Both families ______.",48,260,516,"Helvetica-Bold",17,22,NAVY,"left")
    c.setStrokeColor(BORDER); c.setLineWidth(1.5); c.line(48,228,564,228)
    wrap(c,"One difference is ______.",48,195,516,"Helvetica-Bold",17,22,NAVY,"left")
    c.line(48,168,564,168)
    footer(c,"8"); c.showPage()
    teach_head(c,"We Can Learn and Be Kind")
    wrap(c,"We can learn about a neighbor's festival by listening and asking kind questions. We can say the festival's name and wish our friends a happy celebration. Some families celebrate at home, and some families celebrate with their whole community.",48,H-112,516)
    img(c,"c1-br.jpg",98,250,416,320); chip(c,"kind greetings",306,228)
    footer(c,"9"); c.showPage(); c.save()

def card(c,x,y,w,h,label,fill=white):
    c.setFillColor(fill); c.setStrokeColor(BORDER); c.setLineWidth(1.5)
    c.roundRect(x,y,w,h,12,stroke=1,fill=1)
    wrap(c,label,x+8,y+h/2+6,w-16,"Helvetica-Bold",14.5,18,INK,"center")

def img_fit(c,name,x,y,w,h):
    from PIL import Image as PILImage
    path=os.path.join(PAN,name); iw,ih=PILImage.open(path).size
    scale=min(w/iw,h/ih); dw,dh=iw*scale,ih*scale
    c.drawImage(path,x+(w-dw)/2,y+(h-dh)/2,dw,dh,mask="auto")

def build_practice(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Festivals and Celebrations Practice")
    practice_head(c,"Festivals and Celebrations","Match the Festival","Draw a line from each picture to its festival name.")
    pics=[("clue-diyas.jpg","lighting diyas"),("clue-envelope.jpg","red envelope"),("clue-sweets.jpg","sharing Eid sweets"),("clue-tree.jpg","decorating a tree"),("clue-menorah.jpg","lighting a menorah")]
    names=["Lunar New Year","Hanukkah","Diwali","Eid al-Fitr","Christmas"]
    y=540
    for (pic,cap),name in zip(pics,names):
        c.setFillColor(white); c.setStrokeColor(BORDER); c.setLineWidth(1.2); c.roundRect(58,y,210,102,10,stroke=1,fill=1)
        img_fit(c,pic,62,y+24,202,74)
        wrap(c,cap,58,y+14,210,"Helvetica-Bold",12.5,15,NAVY,"center")
        card(c,370,y+23,194,56,name,SKY); y-=114
    footer(c,"Practice 1"); c.showPage()
    practice_head(c,"Festivals and Celebrations","What Tradition Do You See?","Point to the tradition in each picture. Say the festival name.")
    items=[("diwali-family.jpg","Diwali: diyas and rangoli"),("lunar-family.jpg","Lunar New Year: red envelopes"),("c2-tl.jpg","Eid al-Fitr: sharing sweets")]
    y=480
    for pic,cap in items:
        img(c,pic,68,y,300,140); chip(c,cap,468,y+62,size=12); y-=175
    footer(c,"Practice 2"); c.showPage()
    practice_head(c,"Festivals and Celebrations","Same and Different","Tell or point to one way the pictures are alike and one way they are different.")
    two(c,"christmas-fresh.jpg","hanukkah-fresh.jpg","Christmas","Hanukkah",y=380,h=250)
    chip(c,"Christmas",172,356); chip(c,"Hanukkah",440,356,fill=TEAL)
    wrap(c,"Both families ______.",48,315,516,"Helvetica-Bold",17,22,NAVY,"left")
    c.setStrokeColor(BORDER); c.setLineWidth(1.5); c.line(48,288,564,288)
    wrap(c,"One difference is ______.",48,255,516,"Helvetica-Bold",17,22,NAVY,"left")
    c.line(48,228,564,228)
    wrap(c,"Pointing and saying your answer count.",48,190,516,"Helvetica",14,19,MUTED,"center")
    footer(c,"Practice 3"); c.showPage()
    practice_head(c,"Festivals and Celebrations","Tell About This Festival","Point to a clue in the picture. Finish the sentence in your own words.")
    img(c,"lunar-family.jpg",98,300,416,320)
    wrap(c,"This is ______ because I can see ______.",68,255,476,"Helvetica-Bold",18,24,NAVY,"center")
    c.setStrokeColor(BORDER); c.setLineWidth(1.5); c.roundRect(68,95,476,115,14,stroke=1,fill=0)
    wrap(c,"Draw one clue that tells you the festival.",68,175,476,"Helvetica",14,18,MUTED,"center")
    footer(c,"Practice 4"); c.showPage(); c.save()

def build_guide(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Festivals and Celebrations Parent Guide")
    practice_head(c,"Festivals and Celebrations","Parent Guide","Read the mini-textbook first, then do the practice pages together.",name_date=False)
    y=H-165
    for title,body in [
      ("The big ideas","Neighbors celebrate different festivals. Each example shows what people celebrate and one tradition through a specific family. Customs vary, so the book says some families."),
      ("Pointing and talking count","Pointing and oral answers are welcome on every page. Personal sharing is optional. Every answer can come from the pictures."),
      ("Mini-textbook comparison","Same and Different sample: Both families gather together and share food. One difference is Priya's family lights diyas for Diwali, and Mei's family gives red envelopes for Lunar New Year."),
      ("Talk together","If you like, talk about a celebration your family enjoys, or practice a kind greeting for a neighbor's festival.")]:
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold",17); c.drawString(48,y,title); y-=24
        y=wrap(c,body,48,y,516,"Helvetica",14.5,20)-16
    footer(c,"Guide 1"); c.showPage()
    practice_head(c,"Festivals and Celebrations","Answer Key","Accept any answer your child can explain from the picture.",name_date=False)
    y=H-165
    for title,body in [
      ("Page 1, Match the Festival","Lighting diyas: Diwali. Red envelope: Lunar New Year. Sharing Eid sweets: Eid al-Fitr. Decorating a tree: Christmas. Lighting a menorah: Hanukkah."),
      ("Page 2, What Tradition Do You See?","Diwali: diyas and rangoli. Lunar New Year: red envelopes and reunion meal. Eid al-Fitr: sharing sweets and visiting family."),
      ("Page 3, Same and Different","Accept picture-based answers, for example: Both families use lights. One difference is one family decorates a tree, and the other lights candles on a menorah."),
      ("Page 4, Tell About This Festival","Lunar New Year. Accept: This is Lunar New Year because I can see red envelopes, lanterns, or the reunion meal.")]:
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold",16); c.drawString(48,y,title); y-=22
        y=wrap(c,body,48,y,516,"Helvetica",14,19)-12
    footer(c,"Guide 2"); c.showPage(); c.save()

if __name__=="__main__":
    build_teach(os.path.join(OUT,"festivals-textbook-review-v7.pdf"))
    build_practice(os.path.join(OUT,"festivals-practice-review-v7.pdf"))
    build_guide(os.path.join(OUT,"festivals-parent-guide-review-v7.pdf"))
    print("built")

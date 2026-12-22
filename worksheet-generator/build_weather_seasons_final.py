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
OUT=os.path.join(BASE,"final"); os.makedirs(OUT,exist_ok=True)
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
    chip(c,la,172,y-24); chip(c,lb,440,y-24,fill=TEAL)

def build_teach(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Weather and Seasons Change Our Day")
    #1 cover
    c.setFillColor(CREAM); c.rect(0,0,W,H,stroke=0,fill=1)
    c.setFillColor(TEAL); c.rect(0,H-14,W,14,stroke=0,fill=1)
    draw_logo(c,48,H-72)
    wrap(c,"Weather and Seasons",48,H-130,516,"Helvetica-Bold",36,42,NAVY,"center")
    wrap(c,"Change Our Day",48,H-172,516,"Helvetica-Bold",36,42,NAVY,"center")
    wrap(c,"What We Wear, Where We Go, and How We Help",48,H-202,516,"Helvetica",17,22,MUTED,"center")
    img(c,"s1-tl.jpg",48,300,248,250); img(c,"s1-tr.jpg",316,300,248,250)
    chip(c,"sunny day",172,276); chip(c,"snowy day",440,276,fill=TEAL)
    wrap(c,"The same park can look very different. Weather and seasons change what people do.",78,225,456,"Helvetica",17,24,INK,"center")
    footer(c,"1"); c.showPage()
    #2
    teach_head(c,"Weather Can Change")
    wrap(c,"Weather is what the sky and air are like today. It can change in one day.",48,H-112,516)
    two(c,"s1-bl.jpg","s1-br.jpg","sunny morning","rainy afternoon",y=260,h=310)
    wrap(c,"In the morning, children walk to school in the sun. Later, rain falls, so they wear raincoats, carry umbrellas, and splash through puddles in boots.",48,190,516)
    footer(c,"2"); c.showPage()
    #3
    teach_head(c,"Seasons Change Slowly")
    wrap(c,"A season is a part of the year. In Michigan, the seasons change slowly: spring, summer, fall, and winter.",48,H-112,516)
    for (nm,lab,x,y) in [("s2-tl.jpg","spring",48,390),("s2-tr.jpg","summer",316,390),("s2-bl.jpg","fall",48,130),("s2-br.jpg","winter",316,130)]:
        img(c,nm,x,y,248,235); chip(c,lab,x+124,y+20)
    footer(c,"3"); c.showPage()
    #4
    teach_head(c,"Dress for the Day")
    wrap(c,"Clothes help our bodies feel safe and comfortable. We choose clothes for the weather.",48,H-112,516)
    two(c,"s3-tl.jpg","s3-tr.jpg","snowy day","hot sunny day",y=270,h=300)
    wrap(c,"On a snowy day, a warm coat, hat, mittens, and boots keep out the cold. On a hot sunny day, light clothes, a sun hat, and a water bottle help.",48,200,516)
    footer(c,"4"); c.showPage()
    #5
    teach_head(c,"Plans Can Change")
    wrap(c,"Grown-ups check the weather and choose a plan that fits the day.",48,H-112,516)
    two(c,"s3-bl.jpg","s3-br.jpg","picnic under cover","sledding in snow",y=270,h=300)
    wrap(c,"Rain can move a picnic under a roof. Snow can slow travel, and it can also make sledding possible. The weather changed, so the plan changed.",48,200,516)
    footer(c,"5"); c.showPage()
    #6
    teach_head(c,"Play Changes with the Seasons")
    wrap(c,"In Michigan, the same park gives us different ways to play across the year.",48,H-112,516)
    for (nm,lab,x,y) in [("s4-tl.jpg","swim in summer",48,390),("s2-bl.jpg","leaf piles in fall",316,390),("s3-br.jpg","sled in winter",48,130),("s4-bl.jpg","puddle boots in spring",316,130)]:
        img(c,nm,x,y,248,235); chip(c,lab,x+124,y+20)
    footer(c,"6"); c.showPage()
    #7
    teach_head(c,"Getting There Can Change")
    wrap(c,"Weather changes how people travel, and so do land and water.",48,H-112,516)
    img(c,"s1-br.jpg",48,445,248,185); img(c,"s5-bl.jpg",316,445,248,185)
    wrap(c,"Rain starts, so the children carry umbrellas on their walk.",48,422,248,"Helvetica",14.5,19)
    wrap(c,"Snow covers the path, so a grown-up clears it before the family walks out.",316,422,248,"Helvetica",14.5,19)
    img(c,"bridge-crossing.jpg",48,150,516,190)
    chip(c,"cross the stream on a bridge",306,172)
    wrap(c,"A stream is in the way, so people use a bridge to cross it.",48,122,516,"Helvetica",14.5,19,INK,"center")
    footer(c,"7"); c.showPage()
    #8 same event side by side
    teach_head(c,"One Rainy Market, Two Changes")
    wrap(c,"Rain falls on the market. People answer the same weather in two ways.",48,H-112,516)
    two(c,"s5-tl.jpg","s5-tr.jpg","change what we do","change the place",y=285,h=285)
    wrap(c,"Shoppers put on raincoats and open umbrellas. They changed what they do. The seller puts up a canopy. The seller changed the place.",48,215,516)
    c.setFillColor(PALE); c.roundRect(48,105,516,62,14,stroke=0,fill=1)
    wrap(c,"Change what we do.  Change the place.",48,145,516,"Helvetica-Bold",19,24,NAVY,"center")
    footer(c,"8"); c.showPage()
    #9 modify
    teach_head(c,"We Change the Place")
    wrap(c,"People change places to make them safer and more useful.",48,H-112,516)
    two(c,"s5-bl.jpg","s5-br.jpg","clear the snowy path","shade, garden, bridge",y=270,h=300)
    wrap(c,"A grown-up clears snow so people can walk safely. Shade over a bench, a watered garden, and a small bridge over a stream help people use the place.",48,200,516)
    footer(c,"9"); c.showPage()
    #10 recap
    c.setFillColor(TEAL); c.rect(0,H-14,W,14,stroke=0,fill=1)
    c.setFillColor(NAVY); c.setFont("Helvetica-Bold",24); c.drawString(48,H-62,"Weather and Seasons Change What We Do")
    c.setStrokeColor(GOLD); c.setLineWidth(3); c.line(48,H-74,150,H-74)
    wrap(c,"Weather and seasons change our clothes, plans, play, and travel.",48,H-112,516)
    for (nm,lab,x,y) in [("s1-tl.jpg","play outside",48,390),("s1-br.jpg","carry an umbrella",316,390),("s2-bl.jpg","play in leaves",48,165),("s1-tr.jpg","dress warmly for snow",316,165)]:
        img(c,nm,x,y,248,210); chip(c,lab,x+124,y+20)
    wrap(c,"We can change what we do, and sometimes we change the place.",48,105,516,"Helvetica-Bold",18,24,NAVY,"center")
    footer(c,"10"); c.showPage(); c.save()

def card(c,x,y,w,h,label,fill=white):
    c.setFillColor(fill); c.setStrokeColor(BORDER); c.setLineWidth(1.5)
    c.roundRect(x,y,w,h,12,stroke=1,fill=1)
    wrap(c,label,x+8,y+h/2+6,w-16,"Helvetica-Bold",15,19,INK,"center")

def build_practice(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Weather and Seasons Change Our Day Practice")
    # P1 clothing
    practice_head(c,"Weather and Seasons","What Would You Wear or Bring?","Circle two helpful things for each day. Say why for one day.")
    rows=[("s6-tr.jpg","cool, windy fall day",["swimsuit","warm jacket","closed shoes","sun hat"]),
          ("s6-bl.jpg","icy morning",["boots","sandals","shorts","warm coat"]),
          ("s6-br.jpg","hot beach day",["sun hat","mittens","water bottle","snow boots"])]
    y=470
    for nm,lab,opts in rows:
        img(c,nm,48,y,170,150); chip(c,lab,133,y-22,size=12)
        for i,o in enumerate(opts):
            card(c,238+(i%2)*168,y+78-(i//2)*78,156,66,o,PALE)
        y-=185
    footer(c,"Practice 1"); c.showPage()
    # P2 plan
    practice_head(c,"Weather and Seasons","Change the Plan","Point to the safer new plan for each picture.")
    rows=[("s1-br.jpg","Rain starts at outdoor reading time.",["Keep books in the rain","Read inside"]),
          ("s1-tr.jpg","Snow covers the playground.",["Play in the snow with a grown-up","Climb the icy playground equipment"]),
          ("s4-br.jpg","Thunder is heard at the park.",["Stay under a tall tree","Go inside with a grown-up"])]
    y=475
    for nm,txt,opts in rows:
        img(c,nm,48,y,190,145)
        wrap(c,txt,256,y+118,300,"Helvetica-Bold",16,21)
        card(c,256,y+42,300,58,opts[0],PALE); card(c,256,y-24,300,58,opts[1],WARM)
        y-=185
    footer(c,"Practice 2"); c.showPage()
    # P3 seasons match
    practice_head(c,"Weather and Seasons","Same Park, Four Seasons","Match each activity to the season that fits best in these pictures.")
    acts=["build a snowman","play in the sprinkler","play in the leaves","splash in puddles"]
    pics=[("season-summer.jpg","summer"),("season-winter.jpg","winter"),("season-spring.jpg","spring"),("season-fall.jpg","fall")]
    for i,(a,(nm,lab)) in enumerate(zip(acts,pics)):
        top=632-i*132
        card(c,48,top-98,205,92,a,SKY if i%2==0 else WARM)
        img(c,nm,340,top-108,200,108); chip(c,lab,440,top-124,size=12)
    footer(c,"Practice 3"); c.showPage()
    # P4 sort
    practice_head(c,"Weather and Seasons","Change What We Do or Change the Place?","Look at each picture. Circle or point to what changed.")
    for x,txt,ans in [(48,"I put on boots.","I changed what I do."),(316,"I shovel snow off the path.","I changed the place.")]:
        c.setFillColor(SKY if x==48 else WARM); c.setStrokeColor(BORDER); c.setLineWidth(1.5)
        c.roundRect(x,548,248,82,12,stroke=1,fill=1)
        wrap(c,txt,x+12,606,224,"Helvetica",14,18,INK,"center")
        wrap(c,ans,x+12,578,224,"Helvetica-Bold",14.5,18,NAVY,"center")
    items=[("s5-tl.jpg","wear raincoats"),("s5-bl.jpg","clear snow from the path"),("s1-br.jpg","carry umbrellas"),
           ("s5-br.jpg","put up shade"),("mittens.jpg","wear mittens"),("planting.jpg","plant flowers by a path")]
    for i,(nm,lab) in enumerate(items):
        x=48+(i%3)*176; y=405-(i//3)*205
        img(c,nm,x,y,160,112); chip(c,lab,x+80,y+16,size=10.5)
        for j,ch in enumerate(["Change what we do","Change the place"]):
            bx=x+j*82
            c.setFillColor(white); c.setStrokeColor(BORDER); c.setLineWidth(1.2)
            c.roundRect(bx,y-52,78,42,9,stroke=1,fill=1)
            wrap(c,ch,bx+3,y-24,72,"Helvetica-Bold",9.5,12,INK,"center")
    footer(c,"Practice 4"); c.showPage()
    # P5 rainy market fresh
    practice_head(c,"Weather and Seasons","Tell About a Rainy Market","Point to or say one thing someone changed because of the rain. Tell why.")
    img(c,"s6-tl.jpg",68,250,476,360)
    wrap(c,"What did someone change? Why did the rain make that a good idea?",68,215,476,"Helvetica-Bold",18,24,NAVY,"center")
    c.setStrokeColor(BORDER); c.setLineWidth(1.5); c.roundRect(68,80,476,105,14,stroke=1,fill=0)
    wrap(c,"Draw one helpful thing for a rainy day.",68,160,476,"Helvetica",14,18,MUTED,"center")
    footer(c,"Practice 5"); c.showPage(); c.save()

def build_guide(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Weather and Seasons Parent Guide")
    practice_head(c,"Weather and Seasons","Parent Guide","Read the mini-textbook first, then do the practice pages together.",name_date=False)
    y=H-165
    for title,body in [
      ("The two big ideas","Weather and seasons change what people wear, where they go, what they do, and how they travel. Sometimes people change what they do, like putting on raincoats. Sometimes people change the place, like a seller putting up a canopy. Grown-ups may call these adapting and modifying. Children only need the plain words."),
      ("Pointing and talking count","Pointing and oral answers are welcome on every page. Your child may say, tell, point, circle, or draw an answer instead of writing it."),
      ("Safety notes","Thunder means go inside with a grown-up and wait there. Icy paths and snowy steps are for grown-ups to clear, never near roads. On hot days, children need water, shade, and rest. Swimming and sledding always need a grown-up watching.")]:
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold",17); c.drawString(48,y,title); y-=24
        y=wrap(c,body,48,y,516,"Helvetica",14.5,20)-16
    footer(c,"Guide 1"); c.showPage()
    practice_head(c,"Weather and Seasons","Answer Key","Accept any answer your child can explain from the picture.",name_date=False)
    y=H-165
    for title,body in [
      ("Page 1, What Would You Wear or Bring?","Cool, windy fall day: warm jacket and closed shoes. Icy morning: warm coat and boots. Hot beach day: sun hat and water bottle."),
      ("Page 2, Change the Plan","Read inside. Play in the snow with a grown-up, not on the icy playground equipment. Thunder: go inside with a grown-up."),
      ("Page 3, Same Park, Four Seasons","Build a snowman to winter. Play in the sprinkler to summer. Play in the leaves to fall. Splash in puddles to spring."),
      ("Page 4, Change What We Do or Change the Place?","Change what we do: wear raincoats, carry umbrellas, wear mittens. Change the place: clear snow from the path, put up shade, plant flowers by a path."),
      ("Page 5, Tell About a Rainy Market","Accept any answer supported by the picture, with a reason. Examples: shoppers wear raincoats to stay dry, A shopper opens an umbrella to stay dry, the seller's canopy keeps the apples and shoppers dry, people step around puddles in boots."),
      ("Look outside together","Check today's weather together. Choose clothes for it and name one plan the weather changes today.")]:
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold",16); c.drawString(48,y,title); y-=22
        y=wrap(c,body,48,y,516,"Helvetica",14,19)-12
    footer(c,"Guide 2"); c.showPage(); c.save()

if __name__=="__main__":
    build_teach(os.path.join(OUT,"weather-seasons-textbook-final.pdf"))
    build_practice(os.path.join(OUT,"weather-seasons-practice-final.pdf"))
    build_guide(os.path.join(OUT,"weather-seasons-parent-guide-final.pdf"))
    print("built")

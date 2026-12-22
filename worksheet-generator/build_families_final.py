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
OUT=os.path.join(BASE,"review-v4"); os.makedirs(OUT,exist_ok=True)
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
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Families Then and Now")
    c.setFillColor(CREAM); c.rect(0,0,W,H,stroke=0,fill=1)
    c.setFillColor(TEAL); c.rect(0,H-14,W,14,stroke=0,fill=1); draw_logo(c,48,H-72)
    wrap(c,"Families Then and Now",48,H-130,516,"Helvetica-Bold",36,42,NAVY,"center")
    wrap(c,"Meals, Stories, Games, and Celebrations We Share",48,H-168,516,"Helvetica",17,22,MUTED,"center")
    img(c,"f3-tl.jpg",48,300,248,250); img(c,"f3-bl.jpg",316,300,248,250)
    chip(c,"long ago",172,276); chip(c,"today",440,276,fill=TEAL)
    wrap(c,"Follow Maya's family. A meal and a story are shared, then shared again.",78,225,456,"Helvetica",17,24,INK,"center")
    footer(c,"1"); c.showPage()
    pages=[
     ("Families Are Alike and Different","Families can be big or small. Children may live with parents, grandparents, aunts, uncles, or other grown-ups who care for them. Every family shares love and care.","f1-tl.jpg","f1-br.jpg","cooking together","celebrating together"),
     ("Meals We Share","Food is one part of culture. This family shares flatbreads, rice, and curries. This family shares noodles and dumplings. The foods are different. Eating together is the same.","f4-tl-nodot.jpg","f4-tr.jpg","flatbreads and curries","noodles and dumplings"),
     ("Words and Stories","Families share language and stories. Long ago, Grandma Rosa told Maya a story. Today, Maya tells Leo the same story. The words pass from one generation to the next.","f3-tr.jpg","f3-br.jpg","Grandma Rosa tells Maya","Maya tells Leo"),
     ("Games and Play","Families pass on games too. Grandparents teach a board game. Children play a circle game outside. Play can look different, and it still brings people together.","f1-bl.jpg","f4-bl.jpg","a board game","a circle game"),
     ("Celebrations and Traditions","A tradition is something a family does again and again and shares. One family celebrates with a birthday cake. One family celebrates with lanterns and lights. Families can share a tradition in different ways.","f1-br.jpg","f4-br.jpg","birthday cake","lanterns and lights"),
     ("Family Life Long Ago","Long ago, this family cooked on a wood stove. Children played with a hoop outside. Look at the clothes, the stove, and the toys. They are clues about life then.","f2-tl.jpg","f2-tr.jpg","cooking long ago","playing long ago"),
     ("Family Life Today","Today, families cook in modern kitchens and can see grandparents on a video call. I can see cooking together in both pictures. One thing that changed is the stove.","f2-bl.jpg","f2-br.jpg","cooking today","a video call today"),
    ]
    # page 3 two generations special, inserted after page2
    teach_head(c,"Families Are Alike and Different")
    wrap(c,pages[0][1],48,H-112,516)
    two(c,pages[0][2],pages[0][3],pages[0][4],pages[0][5],y=270,h=300)
    wrap(c,"There is no one right kind of family.",48,200,516,"Helvetica-Bold",18,24,NAVY,"center")
    footer(c,"2"); c.showPage()
    teach_head(c,"Three Generations, One Family")
    wrap(c,"Rosa, Maya, and Leo are three generations in one family. Rosa is Maya's mother. Maya is Leo's mother.",48,H-112,516)
    img(c,"family-portrait.jpg",128,215,356,400)
    for lab,x in [("Rosa",205),("Maya",306),("Leo",405)]:
        chip(c,lab,x,192,size=13)
    wrap(c,"Rosa  ->  Maya  ->  Leo",48,155,516,"Helvetica-Bold",17,22,NAVY,"center")
    wrap(c,"We see them across two time periods: long ago, when Maya was a child, and today, when Leo is the child.",48,122,516,"Helvetica",15,20,INK,"center")
    footer(c,"3"); c.showPage()
    for idx,(title,body,a,b,la,lb) in enumerate(pages[1:],4):
        teach_head(c,title); wrap(c,body,48,H-112,516)
        two(c,a,b,la,lb,y=250,h=290)
        footer(c,str(idx)); c.showPage()
    teach_head(c,"What Families Pass On")
    wrap(c,"Families pass on recipes, stories, songs, games, and ways of celebrating. They also pass on helping jobs, like cooking, cleaning, and caring for one another.",48,H-112,516)
    img(c,"soup-teaching.jpg",48,240,516,330); chip(c,"Leo washes the vegetables",306,262)
    wrap(c,"Maya teaches Leo how to make Rosa's soup, in the blue pot. Leo helps by washing the vegetables. The recipe and the helping are both passed on.",48,205,516)
    wrap(c,"Some things change. Sharing stays.",48,125,516,"Helvetica-Bold",18,24,NAVY,"center")
    footer(c,"10"); c.showPage(); c.save()

def card(c,x,y,w,h,label,fill=white):
    c.setFillColor(fill); c.setStrokeColor(BORDER); c.setLineWidth(1.5)
    c.roundRect(x,y,w,h,12,stroke=1,fill=1)
    wrap(c,label,x+8,y+h/2+6,w-16,"Helvetica-Bold",15,19,INK,"center")

def build_practice(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Families Then and Now Practice")
    practice_head(c,"Families Then and Now","Who Is in This Family?","In each of the two pictures at the top, point to a grandparent, a parent, and a child.")
    img(c,"f4-tl-nodot.jpg",48,415,248,215); img(c,"garden-three-gen.jpg",316,415,248,215)
    wrap(c,"Grandmother, mother, father, and their children share a meal.",48,400,248,"Helvetica",13,17,MUTED,"center")
    wrap(c,"Grandfather, his daughter, and her child plant flowers.",316,400,248,"Helvetica",13,17,MUTED,"center")
    wrap(c,"Connect one grandparent to one grandchild.",48,345,516,"Helvetica-Bold",16,21,NAVY,"center")
    img(c,"f1-bl.jpg",140,110,332,205)
    wrap(c,"Grandparents play a board game with their grandchildren.",140,95,332,"Helvetica",13,17,MUTED,"center")
    footer(c,"Practice 1"); c.showPage()
    practice_head(c,"Families Then and Now","Eat, Play, or Celebrate?","Point to each picture. Say eat, play, or celebrate.")
    items=[("f4-tr.jpg","noodles together"),("f4-bl.jpg","circle game"),("f1-br.jpg","birthday cake"),("f1-tl.jpg","cooking together"),("f4-br.jpg","lanterns and lights"),("f1-bl.jpg","board game")]
    for i,(nm,lab) in enumerate(items):
        x=48+(i%3)*176; y=405-(i//3)*215
        img(c,nm,x,y,160,150); chip(c,lab,x+80,y-24,size=11)
    wrap(c,"Say one tradition this family shares.",48,105,516,"Helvetica-Bold",16,21,NAVY,"center")
    footer(c,"Practice 2"); c.showPage()
    practice_head(c,"Families Then and Now","Then or Now?","Circle then or now. Say the clue that tells you.")
    items=[("f2-tl.jpg","wood stove"),("f2-br.jpg","video call"),("hoop-crop.jpg","wooden hoop"),("f2-bl.jpg","modern kitchen")]
    for i,(nm,lab) in enumerate(items):
        x=48+(i%2)*268; y=455-(i//2)*270
        img(c,nm,x,y,248,165); chip(c,lab,x+124,y-22,size=12)
        card(c,x,y-78,118,42,"then",SKY); card(c,x+130,y-78,118,42,"now",WARM)
    footer(c,"Practice 3"); c.showPage()
    practice_head(c,"Families Then and Now","Same or Different?","Look at what the families do. Circle same or different, and say why.")
    rows=[("f4-tl-nodot.jpg","f4-tr.jpg","Both families share a meal."),("f1-bl.jpg","f4-br.jpg","One family plays a game. One family celebrates.")]
    y=400
    for a,b,txt in rows:
        img(c,a,48,y,200,190); img(c,b,268,y,200,190)
        card(c,478,y+110,86,52,"same",SKY); card(c,478,y+42,86,52,"different",WARM)
        wrap(c,txt,48,y-32,516,"Helvetica",14.5,19,MUTED,"center")
        y-=275
    footer(c,"Practice 4"); c.showPage()
    practice_head(c,"Families Then and Now","Tell About This Family","Make one observation about this family. Point to the clue that supports it.")
    img(c,"f4-br.jpg",68,270,476,350)
    wrap(c,"I can see ______. The clue is ______.",68,225,476,"Helvetica-Bold",18,24,NAVY,"center")
    c.setStrokeColor(BORDER); c.setLineWidth(1.5); c.roundRect(68,80,476,105,14,stroke=1,fill=0)
    wrap(c,"Draw one thing this family shares.",68,160,476,"Helvetica",14,18,MUTED,"center")
    footer(c,"Practice 5"); c.showPage(); c.save()

def build_guide(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Families Then and Now Parent Guide")
    practice_head(c,"Families Then and Now","Parent Guide","Read the mini-textbook first, then do the practice pages together.",name_date=False)
    y=H-165
    for title,body in [
      ("The big ideas","Families share culture through foods, languages, stories, games, and celebrations. Everyday family life changes over time, and some things, like eating together and helping, stay the same. A tradition is something a family does again and again and shares."),
      ("Pointing and talking count","Pointing and oral answers are welcome on every page. Your child may say, tell, point, circle, or draw an answer instead of writing it. All answers come from the pictured families."),
      ("Talk together, only if you wish","Personal family sharing is optional. If you like, talk about a family food, game, story, or celebration. No family tree, photos, or personal details are needed to finish any page.")]:
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold",17); c.drawString(48,y,title); y-=24
        y=wrap(c,body,48,y,516,"Helvetica",14.5,20)-16
    footer(c,"Guide 1"); c.showPage()
    practice_head(c,"Families Then and Now","Answer Key","Accept any answer your child can explain from the picture.",name_date=False)
    y=H-165
    for title,body in [
      ("Page 1, Who Is in This Family?","Use the captions as clues. Meal picture: grandmother is the grandparent, mother and father are the parents, and the young people are their children. Garden picture: grandfather is the grandparent, his daughter is the parent, and her child is the child. Board game: accept any grandparent to grandchild pairing."),
      ("Page 2, Eat, Play, or Celebrate?","Eat: noodles together, cooking together. Play: circle game, board game. Celebrate: birthday cake, lanterns and lights."),
      ("Page 3, Then or Now?","Then: wood stove, wooden hoop. Now: video call, modern kitchen. The clue is the object or clothes in the picture."),
      ("Page 4, Same or Different?","First pair same, both share a meal. Second pair different, one plays a game and one celebrates."),
      ("Page 5, Tell About This Family","Accept one observation with a pointed clue, for example: I can see a celebration. The clue is the lanterns and lights."),
      ("Look together","Name one thing families share and one way family life has changed.")]:
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold",16); c.drawString(48,y,title); y-=22
        y=wrap(c,body,48,y,516,"Helvetica",14,19)-12
    footer(c,"Guide 2"); c.showPage(); c.save()

if __name__=="__main__":
    build_teach(os.path.join(OUT,"families-textbook-review-v4.pdf"))
    build_practice(os.path.join(OUT,"families-practice-review-v4.pdf"))
    build_guide(os.path.join(OUT,"families-parent-guide-review-v4.pdf"))
    print("built")

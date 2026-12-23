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

def half(c,x,title,body,pic,cap):
    wrap(c,title,x,H-112,248,"Helvetica-Bold",19,24,NAVY,"center")
    wrap(c,body,x,H-145,248,"Helvetica",15.5,21,INK,"left")
    img(c,pic,x,215,248,235); chip(c,cap,x+124,192,size=12)

def build_teach(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("U.S. National Holidays")
    c.setFillColor(CREAM); c.rect(0,0,W,H,stroke=0,fill=1)
    c.setFillColor(TEAL); c.rect(0,H-14,W,14,stroke=0,fill=1); draw_logo(c,48,H-72)
    wrap(c,"U.S. National Holidays",48,H-130,516,"Helvetica-Bold",36,42,NAVY,"center")
    wrap(c,"Days We Remember Together",48,H-168,516,"Helvetica",17,22,MUTED,"center")
    img(c,"h1-tl.jpg",48,300,248,250); img(c,"h2-tr.jpg",316,300,248,250)
    chip(c,"a parade",172,276); chip(c,"helping together",440,276,fill=TEAL)
    wrap(c,"Each holiday helps us remember or honor someone or something important.",78,225,456,"Helvetica",17,24,INK,"center")
    footer(c,"1"); c.showPage()
    teach_head(c,"Why We Have National Holidays")
    wrap(c,"A national holiday is a special day for the whole country. It is not just a day off. It helps everyone remember an important event, or honor important people, together.",48,H-112,516)
    two(c,"h1-br.jpg","h1-tr.jpg","celebrating together","making thank-you cards",y=270,h=300)
    wrap(c,"Ask: who or what does this day help us remember?",48,200,516,"Helvetica-Bold",17,23,NAVY,"center")
    footer(c,"2"); c.showPage()
    teach_head(c,"Thanksgiving")
    wrap(c,"Thanksgiving is on the fourth Thursday in November. Many families share a meal and give thanks for food, family, and friends. The day also reminds us that Native American peoples have lived on this land for a very long time, and their cultures are still here today. Families observe the day in different ways, and some use it to help others.",48,H-112,516)
    two(c,"h3-tl.jpg","h1-bl.jpg","sharing a meal","harvest foods",y=250,h=290)
    footer(c,"3"); c.showPage()
    teach_head(c,"Two Freedom Days")
    half(c,48,"Independence Day, July 4","On July 4, 1776, leaders approved the Declaration of Independence. It said the colonies wanted to be independent from Great Britain. We observe July 4 to celebrate our country's birthday and its freedom.","h3-tr.jpg","fireworks on July 4")
    half(c,316,"Juneteenth, June 19","Long ago, many Black people were enslaved and not free. On June 19, 1865, enslaved people in Texas learned they were free. We observe Juneteenth to celebrate freedom and remember that freedom is for everyone.","h3-bl.jpg","a Juneteenth celebration")
    footer(c,"4"); c.showPage()
    teach_head(c,"Remember and Thank")
    half(c,48,"Memorial Day","Memorial Day is the last Monday in May. We remember people in the armed forces who died while serving our country. Families may place flags and flowers and think of them quietly.","h3-br.jpg","flags and flowers")
    half(c,316,"Veterans Day","Veterans Day is November 11. We honor and thank veterans, people who served in the armed forces. Children may say thank you, make cards, or listen to their stories.","h2-tl.jpg","thanking veterans")
    footer(c,"5"); c.showPage()
    teach_head(c,"Martin Luther King Jr. Day")
    wrap(c,"This day is the third Monday in January. Dr. King helped lead peaceful marches for equal rights for Black Americans. We honor him by being kind, treating others fairly, and helping our community, like planting this garden together.",48,H-112,516)
    img(c,"h2-tr.jpg",98,250,416,320); chip(c,"helping the community",306,228)
    footer(c,"6"); c.showPage()
    teach_head(c,"Presidents Day and Labor Day")
    half(c,48,"Presidents Day","Presidents Day is the third Monday in February. It began as George Washington's birthday. Now we honor Washington, Abraham Lincoln, and other presidents who led our country.","h2-bl.jpg","Washington and Lincoln")
    half(c,316,"Labor Day","Labor Day is the first Monday in September. We honor workers and the jobs people do, like teaching, building, nursing, and farming. Their work helps everyone.","h2-br.jpg","workers we honor")
    footer(c,"7"); c.showPage()
    teach_head(c,"Holidays We Learned About")
    rows=[("Thanksgiving","give thanks and share"),("Independence Day","the colonies declared independence"),("Juneteenth","freedom for enslaved people"),("Memorial Day","remember those who died serving"),("Veterans Day","thank people who served"),("Martin Luther King Jr. Day","fairness and helping others"),("Presidents Day","honor presidents who led"),("Labor Day","honor workers")]
    y=H-130
    for name,why in rows:
        c.setFillColor(white); c.setStrokeColor(BORDER); c.roundRect(68,y-34,476,46,10,stroke=1,fill=1)
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold",15); c.drawString(84,y-14,name)
        c.setFillColor(INK); c.setFont("Helvetica",14); c.drawRightString(528,y-14,why)
        y-=56
    wrap(c,"This holiday helps us remember ______.",48,y-8,516,"Helvetica-Bold",17,23,NAVY,"center")
    footer(c,"8"); c.showPage(); c.save()

def card(c,x,y,w,h,label,fill=white):
    c.setFillColor(fill); c.setStrokeColor(BORDER); c.setLineWidth(1.5)
    c.roundRect(x,y,w,h,12,stroke=1,fill=1)
    wrap(c,label,x+8,y+h/2+6,w-16,"Helvetica-Bold",14.5,18,INK,"center")

def build_practice(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("U.S. National Holidays Practice")
    practice_head(c,"U.S. National Holidays","Match the Holiday","Draw a line from each picture to its holiday name.")
    pics=[("h3-tl.jpg","sharing a meal"),("h3-tr.jpg","fireworks"),("h2-tl.jpg","thanking veterans"),("h2-br.jpg","workers")]
    names=["Veterans Day","Thanksgiving","Labor Day","Independence Day"]
    y=515
    for (pic,cap),name in zip(pics,names):
        img(c,pic,48,y,190,110); chip(c,cap,143,y-18,size=11)
        card(c,330,y+24,234,62,name,SKY)
        y-=142
    footer(c,"Practice 1"); c.showPage()
    practice_head(c,"U.S. National Holidays","Why Do We Observe It?","Match each holiday to why people observe it.")
    left=["Juneteenth","Memorial Day","Martin Luther King Jr. Day","Presidents Day"]
    right=["Honor presidents who led our country.","Remember people who died serving.","Celebrate freedom for enslaved people.","Honor fairness and helping others."]
    y=500
    for a,b in zip(left,right):
        card(c,48,y,220,62,a,SKY); card(c,308,y,256,62,b,WARM); y-=95
    wrap(c,"Point to a holiday. Say why we observe it.",48,95,516,"Helvetica-Bold",16,21,NAVY,"center")
    footer(c,"Practice 2"); c.showPage()
    practice_head(c,"U.S. National Holidays","Which Holiday Fits the Clue?","Read or listen to each clue. Circle the one holiday that fits.")
    clues=[("We place flags and flowers and quietly remember people who died serving.",["Memorial Day","Labor Day"]),
           ("Fireworks light the sky for our country's birthday.",["Thanksgiving","Independence Day"]),
           ("We thank people who served in the armed forces.",["Veterans Day","Juneteenth"]),
           ("Families share a meal and give thanks in November.",["Presidents Day","Thanksgiving"])]
    y=580
    for clue,opts in clues:
        y=wrap(c,clue,48,y,516,"Helvetica",16,21)-8
        card(c,48,y-48,248,48,opts[0],SKY); card(c,316,y-48,248,48,opts[1],WARM)
        y-=108
    footer(c,"Practice 3"); c.showPage()
    practice_head(c,"U.S. National Holidays","How Are They Alike and Different?","Say one way they are alike. Say one way they are different.")
    img(c,"h3-br.jpg",48,400,248,220); img(c,"h2-tl.jpg",316,400,248,220)
    chip(c,"Memorial Day",172,376); chip(c,"Veterans Day",440,376,fill=TEAL)
    wrap(c,"Both days ______.",48,330,516,"Helvetica-Bold",17,22,NAVY,"left")
    c.setStrokeColor(BORDER); c.setLineWidth(1.5); c.line(48,300,564,300)
    wrap(c,"One difference is ______.",48,265,516,"Helvetica-Bold",17,22,NAVY,"left")
    c.line(48,215,564,215)
    wrap(c,"Pointing and saying your answer count. You may draw on the lines too.",48,175,516,"Helvetica",14,19,MUTED,"center")
    footer(c,"Practice 4"); c.showPage()
    practice_head(c,"U.S. National Holidays","Tell About This Holiday","Point to a clue in the picture. Finish the sentence in your own words.")
    img(c,"juneteenth-fresh.jpg",68,285,476,335)
    wrap(c,"We observe ______ because ______.",68,240,476,"Helvetica-Bold",19,25,NAVY,"center")
    c.setStrokeColor(BORDER); c.setLineWidth(1.5); c.roundRect(68,85,476,110,14,stroke=1,fill=0)
    wrap(c,"Draw one clue that tells you the holiday.",68,165,476,"Helvetica",14,18,MUTED,"center")
    footer(c,"Practice 5"); c.showPage(); c.save()

def build_guide(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("U.S. National Holidays Parent Guide")
    practice_head(c,"U.S. National Holidays","Parent Guide","Read the mini-textbook first, then do the practice pages together.",name_date=False)
    y=H-165
    for title,body in [
      ("The big ideas","Each national holiday helps us remember an important event or honor important people. Ask who or what the day helps us remember, not just what people do on the day."),
      ("Pointing and talking count","Pointing and oral answers are welcome on every page. Your child may say, tell, point, circle, or draw an answer instead of writing it."),
      ("Two days that are easy to mix up","Memorial Day remembers people in the armed forces who died while serving. Veterans Day honors and thanks all veterans who served."),
      ("Talk together","If you like, talk about how your family observes a holiday. Every answer can also come from the pictures.")]:
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold",17); c.drawString(48,y,title); y-=24
        y=wrap(c,body,48,y,516,"Helvetica",14.5,20)-16
    footer(c,"Guide 1"); c.showPage()
    practice_head(c,"U.S. National Holidays","Answer Key","Accept any answer your child can explain from the picture.",name_date=False)
    y=H-165
    for title,body in [
      ("Page 1, Match the Holiday","Sharing a meal: Thanksgiving. Fireworks: Independence Day. Thanking veterans: Veterans Day. Workers: Labor Day."),
      ("Page 2, Why Do We Observe It?","Juneteenth: celebrate freedom for enslaved people. Memorial Day: remember people who died serving. Martin Luther King Jr. Day: honor fairness and helping others. Presidents Day: honor presidents who led our country."),
      ("Page 3, Which Holiday Fits the Clue?","Memorial Day. Independence Day. Veterans Day. Thanksgiving."),
      ("Page 4, How Are They Alike and Different?","Both days honor people who served. One difference is Memorial Day remembers people who died, and Veterans Day thanks people who served. Accept pointing, saying, or drawing."),
      ("Page 5, Tell About This Holiday","Juneteenth. Accept: We observe Juneteenth because enslaved people in Texas learned they were free, and freedom is for everyone. Pointed clues: the June 19 sign, celebration, music, banners, families together.")]:
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold",16); c.drawString(48,y,title); y-=22
        y=wrap(c,body,48,y,516,"Helvetica",14,19)-12
    footer(c,"Guide 2"); c.showPage(); c.save()

if __name__=="__main__":
    build_teach(os.path.join(OUT,"holidays-textbook-review-v4.pdf"))
    build_practice(os.path.join(OUT,"holidays-practice-review-v4.pdf"))
    build_guide(os.path.join(OUT,"holidays-parent-guide-review-v4.pdf"))
    print("built")

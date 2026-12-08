from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

POSTERS = [
('stop-think-verify','STOP. THINK. VERIFY.','Three seconds can protect your savings.','pause','#087F8C',['STOP before responding to a request.','THINK: is this unexpected or urgent?','VERIFY using an official contact.']),
('qr-upi-pin','SCAN WITH CAUTION','A QR code is not proof of trust.','qr','#6454C7',['Preview the destination before opening.','Check the recipient and amount.','Never enter a UPI PIN to receive money.']),
('screenshot-not-payment','SCREENSHOT ≠ PAYMENT','A picture is not a bank confirmation.','receipt','#087F8C',['Open your own bank or UPI app.','Check the actual incoming transaction.','Release goods only after confirmation.']),
('dont-trust-urgency','DON’T TRUST URGENCY','Scammers want you to act before you think.','clock','#C44A28',['Ignore threats and countdowns.','Do not follow unexpected payment requests.','Contact the organisation independently.']),
('never-share-otp-pin','NEVER SHARE OTP OR UPI PIN','Your secret codes belong to you.','lock','#A23D76',['Never disclose an OTP to a caller.','Never share your UPI PIN.','A refund does not require your UPI PIN.']),
('check-before-click','CHECK BEFORE YOU CLICK','Look at the address, not just the logo.','link','#245DB5',['Check the sender and website domain.','Avoid unexpected or shortened links.','Open the official app or site yourself.']),
('cyber-fraud-call-1930','CYBER FRAUD? CALL 1930','Act quickly. Reporting can help.','phone','#B83B40',['Contact your bank or payment provider.','Call 1930 and visit cybercrime.gov.in.','Save messages and transaction references.']),
('click-mea','STOP CYBER FRAUD','CLICK • MEA Engineering College','shield','#245DB5',['Explore phishing and suspicious links.','Learn QR-code and UPI safety.','Identify fake payment confirmations.'])]

def generate_posters():
    out=Path(__file__).resolve().parents[1]/'generated'/'posters'; out.mkdir(parents=True,exist_ok=True)
    files=[]
    for label,(W,H) in [('A4',(2480,3508)),('A3',(3508,4961))]:
        s=W/1000
        for n,(slug,headline,sub,kind,accent,steps) in enumerate(POSTERS,1):
            im=Image.new('RGB',(W,H),'#F5F3EE'); d=ImageDraw.Draw(im)
            def xy(v): return tuple(round(a*s) for a in v)
            def rect(v,c,r=0): d.rounded_rectangle(xy(v),radius=round(r*s),fill=c)
            def line(v,c,w=12): d.line([xy(p) for p in v],fill=c,width=round(w*s),joint='curve')
            def ellipse(v,c): d.ellipse(xy(v),fill=c)
            def font(sz,b=False):
                for name in (('DejaVuSans-Bold.ttf','arialbd.ttf') if b else ('DejaVuSans.ttf','arial.ttf')):
                    try:return ImageFont.truetype(name,round(sz*s))
                    except OSError:pass
                return ImageFont.load_default(size=round(sz*s))
            def txt(t,x,y,sz,c='#14263C',b=False,maxw=850):
                f=font(sz,b)
                while d.textlength(t,font=f)>maxw*s and sz>8: sz-=1; f=font(sz,b)
                assert d.textlength(t,font=f)<=maxw*s
                d.text(xy((x,y)),t,font=f,fill=c,anchor='lt')
            rect((0,0,1000,510),accent); rect((55,45,945,105),'#14263C',20)
            txt('CLICK  /  CYBER SAFETY',80,61,25,'white',True); txt(f'{n:02d} / 08',805,63,23,'white',True,110)
            words=headline.split(); lines=[]; cur=''
            for word in words:
                test=(cur+' '+word).strip()
                if d.textlength(test,font=font(75,True))>870*s and cur: lines.append(cur); cur=word
                else:cur=test
            lines.append(cur)
            for i,t in enumerate(lines):txt(t,65,145+i*91,75,'white',True,870)
            txt(sub,65,420,31,'white',False,870)
            rect((65,480,935,865),'#14263C',36); ellipse((350,510,650,810),accent)
            white='#FFFFFF'
            if kind=='lock':
                d.arc(xy((435,555,565,695)),180,360,fill=white,width=round(17*s)); rect((405,635,595,760),white,22); ellipse((483,665,517,699),accent); rect((493,685,507,725),accent,5)
            elif kind=='qr':
                for x,y in [(405,560),(525,560),(405,680)]: rect((x,y,x+65,y+65),white,6); rect((x+12,y+12,x+53,y+53),accent,3); rect((x+23,y+23,x+42,y+42),white,2)
                line([(535,700),(555,725),(600,665)],white,16)
            elif kind=='receipt':
                rect((420,545,580,770),white,15); line([(450,590),(550,590)],accent); line([(450,625),(530,625)],accent); line([(450,700),(550,700)],accent); line([(465,655),(535,735)],'#B83B40',15); line([(535,655),(465,735)],'#B83B40',15)
            elif kind=='clock':
                ellipse((402,562,598,758),white); ellipse((420,580,580,740),accent); line([(500,605),(500,660),(550,685)],white,14)
            elif kind=='link':
                d.rounded_rectangle(xy((390,590,525,665)),radius=round(35*s),outline=white,width=round(15*s)); d.rounded_rectangle(xy((475,650,610,725)),radius=round(35*s),outline=white,width=round(15*s)); line([(475,665),(525,645)],white,15)
            elif kind=='phone':
                rect((430,540,570,780),white,20); rect((444,565,556,735),accent,8); txt('1930',455,630,35,white,True,95); ellipse((490,747,510,767),accent)
            elif kind=='shield':
                d.polygon([xy(p) for p in [(500,545),(600,585),(580,710),(500,775),(420,710),(400,585)]],fill=white); line([(450,655),(485,690),(555,615)],accent,18)
            else:
                rect((445,565,480,755),white,10); rect((520,565,555,755),white,10)
            txt('KNOW THE SIGNS  /  TAKE CONTROL',100,820,22,white,True,800)
            for i,t in enumerate(steps):
                y=900+i*112; rect((65,y,935,y+94),'#FFFFFF',18); ellipse((85,y+20,139,y+74),accent); txt(str(i+1),103,y+32,25,white,True,30); txt(t,160,y+32,30,maxw=750)
            rect((0,1255,1000,1415),'#14263C'); txt('CYBER FRAUD?  CALL 1930',65,1280,39,white,True); txt('cybercrime.gov.in  •  MEA Engineering College',65,1340,25,white,False)
            p=out/f'{slug}-{label}.png'; im.save(p,dpi=(300,300),optimize=True); files.append(str(p))
    return files

if __name__=='__main__': generate_posters()

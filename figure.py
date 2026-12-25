"""Vector diagram of a supporting line and its outward ray."""
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas


def render(path):
    c = Canvas(str(path), pagesize=(464, 137), invariant=True)
    ink, teal, grey, rust = map(HexColor, ('#162E42', '#00695D', '#506579', '#A64128'))

    def tag(x, y, s, color=ink, font='Helvetica', size=10):
        c.setFont(font, size)
        c.setFillColor(color)
        c.drawString(x, y, s)

    def dot(x, y, color):
        c.setFillColor(color)
        c.circle(x, y, 3, fill=1, stroke=0)

    c.setFillColor(HexColor('#F3F7F7'))
    c.roundRect(0, 0, 464, 137, 6, fill=1, stroke=0)
    c.setStrokeColor(teal)
    c.setFillColor(HexColor('#D3EAE4'))
    c.setLineWidth(1.45)
    k = c.beginPath()
    k.moveTo(177, 68)
    k.curveTo(177, 106, 118, 125, 79, 115)
    k.curveTo(44, 106, 22, 81, 22, 65)
    k.curveTo(22, 34, 76, 15, 105, 15)
    k.curveTo(151, 15, 177, 37, 177, 68)
    k.close()
    c.drawPath(k, stroke=1, fill=1)
    c.setStrokeColor(grey)
    c.setLineWidth(.9)
    c.setDash([3, 2])
    c.line(177, 7, 177, 130)
    c.setDash()
    c.line(177, 78, 187, 78)
    c.line(187, 78, 187, 68)
    tag(84, 68, 'K', teal, 'Times-Italic', 18)
    tag(69, 48, 'm < 0', teal, 'Times-Italic', 12)
    tag(184, 114, 'm = 0', grey, 'Times-Italic', 12)
    tag(184, 100, 'supporting line', grey, size=9)
    c.setStrokeColor(rust)
    c.setLineWidth(1.55)
    c.line(177, 68, 432, 68)
    tip = c.beginPath()
    tip.moveTo(438, 68)
    tip.lineTo(428, 72)
    tip.lineTo(428, 64)
    tip.close()
    c.setFillColor(rust)
    c.drawPath(tip, stroke=0, fill=1)
    dot(177, 68, ink)
    dot(337, 68, rust)
    tag(183, 52, 'p', ink, 'Times-Italic', 13)
    tag(431, 78, 'n', rust, 'Times-Italic', 14)
    tag(305, 79, 'x = p + sn', rust, 'Times-Italic', 13)
    tag(275, 108, 'EXTERIOR', grey, 'Helvetica-Bold', 8.5)
    c.setLineWidth(.6)
    c.setStrokeColor(grey)
    c.line(177, 36, 337, 36)
    c.line(337, 32, 337, 50)
    tag(254, 21, 's', ink, 'Times-Italic', 12)
    c.save()
    ellipse(path.with_name("ellipse.pdf"))


def ellipse(path):
    from math import cos, sin, pi, hypot
    c = Canvas(str(path), pagesize=(464, 150), invariant=True)
    ink, teal, grey, rust = map(HexColor, ('#162E42', '#00695D', '#70869B', '#A64128'))
    c.setFillColor(HexColor('#F3F7F7'))
    c.roundRect(0, 0, 464, 150, 6, fill=1, stroke=0)
    t, b = 1.3, .5
    a1, a2 = t+b/t, t-b/t
    x1, x2 = t*(1+b)**2/(t**2+b), t*(1-b)**2/(t**2-b)
    def xy(x, y):
        return 149+72*x, 75+72*y
    c.setLineWidth(1.25)
    for k, (a,h,col,tag) in enumerate([(a1,a2,grey,'Sample points z'),
                                    (1+b,1-b,teal,'Boundary of K'),
                                    (x1,x2,rust,'Images X')]):
        c.setFillColor(HexColor('#D3EAE4'))
        c.setStrokeColor(col)
        c.ellipse(*xy(-a,-h), *xy(a,h), fill=int(k==1))
        c.line(306, 98-23*k, 328, 98-23*k)
        c.setFillColor(ink)
        c.setFont('Helvetica',10)
        c.drawString(336,94.5-23*k,tag)
    c.setFillColor(ink)
    c.setStrokeColor(ink)
    c.setLineWidth(1)
    for j in range(6):
        u=(j+.5)*pi/3
        x,y = xy(a1*cos(u),a2*sin(u))
        p,q = xy(x1*cos(u),x2*sin(u))
        length=hypot(p-x,q-y)
        dx,dy = (p-x)/length,(q-y)/length
        c.circle(x,y,2.1,stroke=0,fill=1)
        c.line(x,y,p,q)
        tip = c.beginPath()
        tip.moveTo(p,q)
        for s in (-1,1):
            tip.lineTo(p-6*dx-s*2.5*dy,q-6*dy+s*2.5*dx)
        tip.close()
        c.drawPath(tip,stroke=0,fill=1)
    c.save()

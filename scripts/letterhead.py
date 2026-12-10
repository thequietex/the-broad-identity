from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

INK=RGBColor(0x1D,0x12,0x0E); GREY=RGBColor(0x6B,0x62,0x5C); LAT=RGBColor(0xC2,0x38,0x0F)

def border(p, side, color, sz=6, space=6):
    pPr=p._p.get_or_add_pPr(); b=pPr.find(qn('w:pBdr'))
    if b is None: b=OxmlElement('w:pBdr'); pPr.append(b)
    e=OxmlElement(f'w:{side}'); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),str(sz)); e.set(qn('w:space'),str(space)); e.set(qn('w:color'),color); b.append(e)

def run(p, text, size=11, bold=False, color=INK, italic=False):
    r=p.add_run(text); f=r.font; f.name='Raleway'; f.size=Pt(size); f.bold=bold; f.italic=italic; f.color.rgb=color
    rPr=r._r.get_or_add_rPr(); rf=rPr.find(qn('w:rFonts')); rf.set(qn('w:ascii'),'Raleway'); rf.set(qn('w:hAnsi'),'Raleway'); rf.set(qn('w:cs'),'Raleway')
    return r

def build(style, out):
    d=Document()
    st=d.styles['Normal']; st.font.name='Raleway'; st.font.size=Pt(11); st.font.color.rgb=INK
    st.element.rPr.rFonts.set(qn('w:ascii'),'Raleway'); st.element.rPr.rFonts.set(qn('w:hAnsi'),'Raleway')
    st.paragraph_format.line_spacing=1.2; st.paragraph_format.space_after=Pt(6)
    s=d.sections[0]; s.page_width=Cm(21); s.page_height=Cm(29.7)
    s.left_margin=s.right_margin=Inches(0.9); s.top_margin=Inches(1.4 if style=='clean' else 1.85); s.bottom_margin=Inches(1.0)
    s.header_distance=Inches(0.45); s.footer_distance=Inches(0.4)
    cw=s.page_width-s.left_margin-s.right_margin
    h=s.header; hp=h.paragraphs[0]; hp.paragraph_format.space_after=Pt(0)
    if style=='clean':
        hp.add_run().add_picture('clean-mark-c.png', height=Inches(0.5))
        border(hp,'bottom','C2380F',sz=8,space=10)
    else:
        hp.add_run().add_picture('night-band.jpg', width=cw)
    f=s.footer; fp=f.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
    border(fp,'top','C2380F' if style=='clean' else 'D8CFC6',sz=4,space=8)
    run(fp,'The Broad',8,True,INK)
    run(fp,'   ·   RC [number]   ·   [Address]   ·   [email]   ·   [phone]   ·   [website]',8,False,GREY)
    # body skeleton
    p=d.add_paragraph(); run(p,'[Date]')
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(0); run(p,'[Recipient name]')
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(0); run(p,'[Organisation]')
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(14); run(p,'[Address]')
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(10); run(p,'[Subject: Offer of Employment / Agreement / Contract]',12,True)
    p=d.add_paragraph(); run(p,'Dear [Name],')
    p=d.add_paragraph(); run(p,'[Body text. Replace this paragraph with the letter, offer or agreement.]')
    p=d.add_paragraph(); run(p,'[Second paragraph.]')
    p=d.add_paragraph(); p.paragraph_format.space_before=Pt(14); run(p,'Yours faithfully,')
    p=d.add_paragraph(); p.paragraph_format.space_before=Pt(30); p.paragraph_format.space_after=Pt(0); run(p,'______________________________',11,False,GREY)
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(0); run(p,'[Name]',11,True)
    p=d.add_paragraph(); run(p,'[Title], The Broad',11,False,GREY)
    d.save(out)

build('clean','The-Broad-Letterhead-Clean.docx')
build('night','The-Broad-Letterhead-Night.docx')

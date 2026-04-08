from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

BLACK  = RGBColor(0,0,0)
WHITE  = RGBColor(255,255,255)
GRAY   = RGBColor(80,80,80)

def slide(prs): return prs.slides.add_slide(BLANK)

def title_text(sl, text, top=0.3, size=40, bold=True, color=BLACK, align=PP_ALIGN.CENTER):
    tb = sl.shapes.add_textbox(Inches(0.5), Inches(top), Inches(12.33), Inches(1.2))
    tf = tb.text_frame; tf.word_wrap=True
    p = tf.paragraphs[0]; p.alignment=align
    r = p.add_run(); r.text=text
    r.font.size=Pt(size); r.font.bold=bold; r.font.color.rgb=color
    return tb

def bullets(sl, items, top=1.8, size=22, left=0.7, width=11.9, spacing=0.65):
    tb = sl.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(6.0-top))
    tf = tb.text_frame; tf.word_wrap=True
    for i,item in enumerate(items):
        p = tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_before = Pt(10)
        r = p.add_run()
        r.text = "•  " + item
        r.font.size = Pt(size)
        r.font.color.rgb = BLACK
    return tb

def sub_bullets(sl, items, top=1.8, size=20, left=1.5, width=11.0):
    tb = sl.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(5.5))
    tf = tb.text_frame; tf.word_wrap=True
    for i,item in enumerate(items):
        p = tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_before = Pt(6)
        r = p.add_run()
        r.text = item
        r.font.size = Pt(size)
        r.font.color.rgb = GRAY
    return tb

def divider(sl, top=1.55):
    line = sl.shapes.add_shape(1, Inches(0.5), Inches(top), Inches(12.33), Pt(2))
    line.fill.solid(); line.fill.fore_color.rgb = BLACK
    line.line.fill.background()

# ── SLIDE 1: Title ──────────────────────────────────────────────────────────
s = slide(prs)
tb = s.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.33), Inches(0.6))
tf = tb.text_frame
p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "Dr. B. R. Ambedkar University, Srikakulam"
r.font.size = Pt(18); r.font.color.rgb = BLACK

tb2 = s.shapes.add_textbox(Inches(0.5), Inches(0.85), Inches(12.33), Inches(0.5))
tf2 = tb2.text_frame
p2 = tf2.paragraphs[0]; p2.alignment = PP_ALIGN.CENTER
r2 = p2.add_run(); r2.text = "College of Engineering"
r2.font.size = Pt(18); r2.font.color.rgb = BLACK

tb3 = s.shapes.add_textbox(Inches(0.5), Inches(1.25), Inches(12.33), Inches(0.5))
tf3 = tb3.text_frame
p3 = tf3.paragraphs[0]; p3.alignment = PP_ALIGN.CENTER
r3 = p3.add_run(); r3.text = "Computer Science and Engineering"
r3.font.size = Pt(18); r3.font.color.rgb = BLACK

# Big title
tb4 = s.shapes.add_textbox(Inches(0.5), Inches(2.1), Inches(12.33), Inches(1.8))
tf4 = tb4.text_frame; tf4.word_wrap=True
p4 = tf4.paragraphs[0]; p4.alignment = PP_ALIGN.CENTER
r4 = p4.add_run(); r4.text = "FREELEARN LMS"
r4.font.size = Pt(52); r4.font.bold = True; r4.font.color.rgb = BLACK

tb5 = s.shapes.add_textbox(Inches(0.5), Inches(3.7), Inches(12.33), Inches(0.8))
tf5 = tb5.text_frame
p5 = tf5.paragraphs[0]; p5.alignment = PP_ALIGN.CENTER
r5 = p5.add_run(); r5.text = "Learning Management System for Free Learners"
r5.font.size = Pt(26); r5.font.bold = True; r5.font.color.rgb = BLACK

# Members left
members = ["Killampudi Devivaraprasad (2281951032)",
           "Team Member 2 (Roll No.)",
           "Team Member 3 (Roll No.)",
           "Team Member 4 (Roll No.)",
           "Team Member 5 (Roll No.)"]
tb6 = s.shapes.add_textbox(Inches(0.5), Inches(4.7), Inches(5.5), Inches(2.5))
tf6 = tb6.text_frame; tf6.word_wrap=True
p6 = tf6.paragraphs[0]
r6 = p6.add_run(); r6.text = "Project members"
r6.font.size = Pt(16); r6.font.bold = True; r6.font.underline = True; r6.font.color.rgb = BLACK
for m in members:
    pp = tf6.add_paragraph()
    rr = pp.add_run(); rr.text = m
    rr.font.size = Pt(14); rr.font.color.rgb = BLACK

# Guide right
tb7 = s.shapes.add_textbox(Inches(8.0), Inches(4.7), Inches(5.0), Inches(1.5))
tf7 = tb7.text_frame
p7 = tf7.paragraphs[0]
r7 = p7.add_run(); r7.text = "Under the guidance of"
r7.font.size = Pt(16); r7.font.bold = True; r7.font.underline = True; r7.font.color.rgb = BLACK
pp7 = tf7.add_paragraph()
rr7 = pp7.add_run(); rr7.text = "B. Vyasa Geetha"
rr7.font.size = Pt(14); rr7.font.color.rgb = BLACK
pp8 = tf7.add_paragraph()
rr8 = pp8.add_run(); rr8.text = "Assistant Professor"
rr8.font.size = Pt(14); rr8.font.color.rgb = BLACK

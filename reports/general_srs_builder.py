from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import fitz
import textwrap

OUT = Path(__file__).parent / "General_ML_SRS"
OUT.mkdir(exist_ok=True)
NAVY = "#1B365D"
TEAL = "#2C7A7B"
INK = "#2D3748"
GRAY = "#F7FAFC"

def diagram(name, nodes, edges):
    im = Image.new("RGB", (1500, 680), "white")
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype("segoeui.ttf", 30)
    small = ImageFont.truetype("segoeui.ttf", 24)
    boxes = []
    for label, x, y in nodes:
        x, y = int(x*1500), int(y*680)
        box = (x-165,y-55,x+165,y+55)
        boxes.append(box)
        d.rounded_rectangle(box, 18, fill=GRAY, outline=TEAL, width=4)
        d.multiline_text((x,y), label, font=font, fill=NAVY, anchor="mm", align="center", spacing=3)
    for a,b,label in edges:
        x1,y1,x2,y2 = boxes[a]; u1,v1,u2,v2 = boxes[b]
        ax,ay=(x1+x2)//2,(y1+y2)//2; bx,by=(u1+u2)//2,(v1+v2)//2
        dx,dy=bx-ax,by-ay
        scale=min(165/abs(dx) if dx else 1e9,55/abs(dy) if dy else 1e9)
        sx,sy=ax+dx*scale,ay+dy*scale
        ex,ey=bx-dx*scale,by-dy*scale
        d.line((sx,sy,ex,ey),fill=TEAL,width=5)
        import math
        angle=math.atan2(ey-sy,ex-sx)
        d.polygon([(ex,ey),(ex-20*math.cos(angle-.5),ey-20*math.sin(angle-.5)),(ex-20*math.cos(angle+.5),ey-20*math.sin(angle+.5))],fill=TEAL)
        if label:
            mx,my=(sx+ex)/2,(sy+ey)/2
            d.text((mx,my-20),label,font=small,fill=INK,anchor="mm",stroke_width=3,stroke_fill="white")
    p=OUT/(name+".png"); im.save(p); return p

figs = {}
figs["context"] = diagram("context",[("Student / analyst",.16,.5),("Classification\napplication",.50,.5),("Local files",.84,.5)],[(0,1,"Requests"),(1,2,"Read / save")])
figs["flow"] = diagram("flow",[("CSV input",.13,.5),("Validate",.38,.5),("Transform",.63,.5),("Predict",.87,.5)],[(0,1,"Rows"),(1,2,"Valid data"),(2,3,"Features")])
figs["activity"] = diagram("activity",[("Select file",.15,.25),("Validate data",.5,.25),("Run model",.84,.25),("Review results",.5,.75)],[(0,1,""),(1,2,"Valid"),(2,3,"Results")])
figs["sequence"] = diagram("sequence",[("User",.16,.2),("Interface",.5,.2),("Model service",.84,.2),("Display result",.5,.75)],[(0,1,"Submit"),(1,2,"Predict"),(2,3,"Return"),(3,0,"Show")])
figs["use"] = diagram("use",[("Student",.15,.5),("Load data",.51,.18),("Run prediction",.51,.5),("Review results",.51,.82)],[(0,1,""),(0,2,""),(0,3,"")])
figs["erd"] = diagram("erd",[("Dataset",.16,.5),("Record",.5,.5),("Prediction",.84,.5)],[(0,1,"1 to many"),(1,2,"1 to many")])
figs["arch"] = diagram("architecture",[("UI layer",.16,.5),("Processing layer",.5,.5),("Model / files",.84,.5)],[(0,1,"Request"),(1,2,"Read")])

def canvas():
    im=Image.new("RGB",(1500,680),"white")
    return im, ImageDraw.Draw(im)

font=ImageFont.truetype("segoeui.ttf",28)
tiny=ImageFont.truetype("segoeui.ttf",23)
def label(d,xy,s,f=font):
    d.multiline_text(xy,s,font=f,fill=NAVY,anchor="mm",align="center",spacing=4)
def arrow(d,a,b,dashed=False):
    import math
    x,y=a; u,v=b
    if dashed:
        n=30
        for k in range(0,n,2):
            d.line((x+(u-x)*k/n,y+(v-y)*k/n,x+(u-x)*(k+1)/n,y+(v-y)*(k+1)/n),fill=TEAL,width=3)
    else: d.line((x,y,u,v),fill=TEAL,width=4)
    t=math.atan2(v-y,u-x)
    d.polygon([(u,v),(u-16*math.cos(t-.5),v-16*math.sin(t-.5)),(u-16*math.cos(t+.5),v-16*math.sin(t+.5))],fill=TEAL)
def save(im,key):
    p=OUT/(key+".png"); im.save(p); figs[key]=p

im,d=canvas()
for x,name in [(210,"Student"),(750,"Interface"),(1290,"Model service")]:
    d.rounded_rectangle((x-125,18,x+125,78),12,fill=GRAY,outline=TEAL,width=3)
    label(d,(x,48),name)
    for y in range(88,650,22): d.line((x,y,x,y+11),fill="#A0AEC0",width=3)
d.rectangle((742,165,758,544),fill="#BDE3E3",outline=TEAL,width=2)
d.rectangle((1282,265,1298,432),fill="#BDE3E3",outline=TEAL,width=2)
for a,b,y,s,ret in [(210,742,165,"1. Submit valid record",False),(758,1282,265,"2. Predict",False),(1282,758,432,"3. Class and confidence",True),(742,210,544,"4. Display result",True)]:
    arrow(d,(a,y),(b,y),ret); label(d,((a+b)/2,y-23),s,tiny)
save(im,"sequence")

im,d=canvas()
d.rounded_rectangle((400,15,1470,665),16,outline=TEAL,width=4)
label(d,(935,48),"Classification application")
d.ellipse((130,140,210,220),outline=NAVY,width=5)
d.line((170,220,170,360,110,450),fill=NAVY,width=5)
d.line((170,360,230,450),fill=NAVY,width=5)
d.line((95,280,245,280),fill=NAVY,width=5)
label(d,(170,495),"Student")
for y,s in [(165,"Load data"),(325,"Run prediction"),(485,"Review results"),(600,"Export results")]:
    d.ellipse((680,y-49,1260,y+49),fill=GRAY,outline=TEAL,width=3)
    label(d,(970,y),s)
    d.line((245,280,680,y),fill=TEAL,width=3)
save(im,"use")

im,d=canvas()
for x,title,fields in [(35,"Dataset",["dataset_id (PK)","source_name","loaded_at"]),(535,"Record",["record_id (PK)","dataset_id (FK)","feature_values"]),(1035,"Prediction",["prediction_id (PK)","record_id (FK)","class_label","confidence"])]:
    d.rounded_rectangle((x,155,x+420,500),12,fill=GRAY,outline=TEAL,width=4)
    d.rectangle((x+2,157,x+418,220),fill=NAVY)
    d.text((x+20,167),title,font=font,fill="white")
    for i,f in enumerate(fields): d.text((x+22,240+i*53),f,font=tiny,fill=INK)
for x in [455,955]:
    d.line((x,330,x+80,330),fill=TEAL,width=4)
    label(d,(x+40,296),"1:N",tiny)
save(im,"erd")

im,d=canvas()
for x,title in [(20,"Student"),(760,"Application")]:
    d.rectangle((x,15,x+720,665),outline=TEAL,width=3)
    label(d,(x+360,48),title)
for x,y,s in [(370,150,"Select file"),(1120,260,"Validate input"),(1120,425,"Run model"),(370,560,"Review results")]:
    d.rounded_rectangle((x-185,y-40,x+185,y+40),15,fill=GRAY,outline=TEAL,width=3)
    label(d,(x,y),s)
arrow(d,(555,150),(935,260))
arrow(d,(1120,300),(1120,385))
arrow(d,(935,425),(555,560))
save(im,"activity")

im,d=canvas()
for i,(title,items) in enumerate([
    ("Overview",["Summary cards","Class distribution"]),
    ("Data entry",["Choose CSV","Preview rows"]),
    ("Prediction",["Input fields","Run prediction","Class and confidence"]),
    ("Results",["Filter classes","Results table","Download CSV"]),
    ("Model information",["Evaluation metrics","Feature importance"])
]):
    x=20+i*296
    d.rounded_rectangle((x,100,x+276,575),16,fill=GRAY,outline=TEAL,width=3)
    d.rectangle((x+2,102,x+274,165),fill=NAVY)
    d.text((x+12,116),title,font=tiny,fill="white")
    for j,item in enumerate(items):
        y=200+j*110
        d.rounded_rectangle((x+12,y,x+264,y+82),9,fill="white",outline=TEAL,width=2)
        label(d,(x+138,y+41),item,tiny)
save(im,"mockups")

doc=Document()
sec=doc.sections[0]; sec.page_width=Cm(21); sec.page_height=Cm(29.7)
sec.top_margin=Cm(2.2); sec.bottom_margin=Cm(2.2); sec.left_margin=Cm(2.3); sec.right_margin=Cm(2.3)
normal=doc.styles["Normal"]; normal.font.name="Calibri"; normal.font.size=Pt(11); normal.font.color.rgb=RGBColor.from_string(INK[1:])
for s in ["Title","Heading 1","Heading 2"]:
    doc.styles[s].font.name="Calibri"; doc.styles[s].font.color.rgb=RGBColor.from_string(NAVY[1:])
sec.header.paragraphs[0].text="UNIVERSITY SEMESTER PROJECT    /    SOFTWARE REQUIREMENTS"
footer=sec.footer.paragraphs[0]; footer.text="General ML Classification SRS    •    "
field=OxmlElement("w:fldSimple"); field.set(qn("w:instr"),"PAGE"); footer._p.append(field)
pages=[]
def page(title, blocks):
    pages.append((title,blocks))

page("Software Requirements Specification",[
("p","General Machine-Learning Classification Application"),
("p","University semester project • Version 1.0 • Academic draft"),
("p","Prepared for the course presentation. Student, supervisor, institution and submission date are to be completed by the author."),
("p","Scope note. This is a general educational specification for a tabular classification application. It is an illustrative design, and its requirements and thresholds need confirmation before being treated as implemented project facts.")])
page("Document control and contents",[
("p","Version 1.0 — Initial academic draft. Owner and approval status: to be confirmed."),
("p","Revision history • 1.0 — First issue, prepared for review."),
("p","Contents"),
("p","1. Introduction and scope\n2. Users and environment\n3. Functional requirements\n4. Quality and interfaces\n5. Context and data flow\n6. Activity and sequence\n7. Use cases and data model\n8. Architecture and dictionary\n9. Screen and theme design\n10. Traceability and testing\n11. Glossary and references")])
page("1. Introduction and scope",[
("p","The application supports a student or analyst who needs to load a tabular dataset, check its structure, obtain a class prediction and review the result. The specification describes a small educational application with a browser interface and a saved classification model."),
("p","The scope includes file input, validation, preprocessing, inference, result display and export. Model training may be performed separately for coursework. The application does not make decisions on behalf of users."),
("p","This specification follows the organization principles of IEEE 830 and ISO/IEC/IEEE 29148. It is an academic draft and does not claim certification or verified implementation.")])
page("2. Users and operating environment",[
("p","Student or analyst — supplies records, reviews predictions and exports results. Course reviewer — checks requirements, test evidence and presentation materials. Maintainer — manages the application and updates approved model artifacts."),
("p","Proposed environment — Python, a Streamlit interface, pandas and NumPy for tabular processing, scikit-learn for the model, and Plotly or Matplotlib for charts. Joblib may be used for trusted model artifacts. Exact versions require confirmation."),
("p","The interface is accessed through a modern browser. Local execution and a hosted notebook environment are possible deployment options. Resource limits depend on dataset size and model complexity.")])
page("3. Functional requirements",[
("p","FR-01 Load data | High. Input: a CSV file. Processing: read the file and check required columns. Output: a preview or an actionable error. Acceptance: a valid file displays its row count; a missing column is reported. Verify with valid and invalid files."),
("p","FR-02 Prepare inputs | High. Input: validated records and the stored feature schema. Processing: align columns and apply the fitted preprocessing pipeline. Output: model-ready inputs. Acceptance: column order matches the schema and invalid values are reported. Verify with schema tests."),
("p","FR-03 Predict | High. Input: one or more valid records. Processing: call the saved classifier. Output: a class per record and probabilities when supported. Acceptance: output count equals input count. Verify with known test records."),
("p","FR-04 Export | Medium. Input: prediction results. Processing: serialize results as CSV. Output: a downloadable file. Acceptance: reopening the file preserves row count and prediction columns. Verify by downloading and reading the CSV.")])
page("4. Quality and interface requirements",[
("p","NFR-01 Usability — proposed target: a new user can load a valid example and locate results within five minutes. Verify through an observed walkthrough."),
("p","NFR-02 Performance — proposed target: process 20 valid rows within 10 seconds on the agreed reference machine. Measure after model loading and record hardware and version details."),
("p","NFR-03 Reliability — invalid input must produce a clear message without terminating the interface. Verify with empty files, missing columns and unsupported values."),
("p","Interface requirements — accept CSV input, show validation status and use a clearly labeled export control. Display class names and confidence with units. Confirm file-size limits and supported browsers with the supervisor.")])
page("5. Context and data flow",[
("fig",("context","Figure 1. Context diagram. The user sends requests to the application, which reads or writes local files.")),
("fig",("flow","Figure 2. DFD Level 1. Validated rows pass through transformation before prediction."))])
page("6. Activity and sequence",[
("fig",("activity","Figure 3. Activity overview. The user selects a file, the application validates it, then results are reviewed. Invalid files return to selection.")),
("fig",("sequence","Figure 4. Interaction sequence. The interface requests a prediction and displays the returned result. This is a simplified message view."))])
page("7. Use cases and logical data model",[
("fig",("use","Figure 5. Use-case overview. The student can load data, request predictions and review results.")),
("fig",("erd","Figure 6. Logical data relationships. A dataset contains records, and a record may have multiple prediction runs."))])
page("8. Architecture and data dictionary",[
("fig",("arch","Figure 7. Layered architecture. The interface delegates processing and access to the saved model and files.")),
("p","Dataset ID — identifier for a loaded dataset. Record ID — identifier within that dataset. Feature values — ordered inputs defined by the model schema. Predicted class — output category. Confidence — largest class probability where supported. Run ID — identifies a prediction operation."),
("p","The exact feature names, types and ordering must come from the approved model metadata. This general example does not establish a project-specific schema.")])
page("9. Screen and theme design",[
("fig",("mockups","Figure 8. Five illustrative screen layouts. Controls and labels are proposed.")),
("p","Mockup 1 — Overview: title, dataset summary cards and a class distribution chart."),
("p","Mockup 2 — Data entry: file selector, validation status and a preview table."),
("p","Mockup 3 — Prediction: input summary, run control and predicted class with confidence."),
("p","Mockup 4 — Results: filter controls, results table and CSV download."),
("p","Mockup 5 — Model information: evaluation metrics, feature importance chart and limitations."),
("p","Theme proposal — offer dark and light palettes with consistent labels, visible focus indicators and readable contrast. Use text labels alongside color for status. Verify both themes in the target browser.")])
page("10. Traceability and testing",[
("p","FR-01 → TC-01 valid CSV and TC-02 missing column. FR-02 → TC-03 reordered columns and TC-04 invalid value. FR-03 → TC-05 single record and TC-06 multiple records. FR-04 → TC-07 exported CSV round trip."),
("p","Test strategy — use small deterministic fixtures for unit tests, then run interface acceptance checks with representative input. Record the environment, expected result, actual result and pass or fail status."),
("p","Acceptance criteria — all required columns are checked, predictions align with input rows, and exported results reopen successfully. Proposed quality targets require measurement. No execution results are claimed in this draft.")])
page("11. Glossary, references and future work",[
("p","Classification — assigning a category to a record. Feature — an input variable. Pipeline — ordered preprocessing and prediction steps. Holdout set — records reserved for evaluation. DFD — data-flow diagram. ERD — entity-relationship diagram."),
("p","References — IEEE Std 830-1998, Recommended Practice for Software Requirements Specifications. ISO/IEC/IEEE 29148:2018, Requirements Engineering. Scikit-learn User Guide, https://scikit-learn.org/stable/user_guide.html."),
("p","Future enhancements — consider richer validation messages, accessible chart descriptions and additional evaluation views after user review. Confirm scope before committing to these changes.")])

for i,(title,blocks) in enumerate(pages):
    if i: doc.add_page_break()
    doc.add_heading(title,0 if i==0 else 1)
    for kind,value in blocks:
        if kind=="p": doc.add_paragraph(value)
        else:
            key,caption=value
            doc.add_picture(str(figs[key]),width=Inches(6.1))
            doc.add_paragraph(caption,style="Caption")
doc.save(OUT/"General_ML_SRS.docx")

# Render the same content into a paginated PDF using the same source blocks.
pdf=fitz.open()
pdf_font="C:/Windows/Fonts/segoeui.ttf"
def put(page,xy,text,**kwargs):
    page.insert_text(xy,text,fontname="segoe",fontfile=pdf_font,**kwargs)
for index,(title,blocks) in enumerate(pages):
    p=pdf.new_page(width=595,height=842)
    put(p,(55,35),"UNIVERSITY SEMESTER PROJECT / SOFTWARE REQUIREMENTS",fontsize=9,color=(.1,.21,.36))
    y=85
    for line in textwrap.wrap(title,43):
        put(p,(55,y),line,fontsize=21,color=(.1,.21,.36)); y+=27
    y+=15
    for kind,value in blocks:
        if kind=="p":
            for para in value.splitlines():
                for line in textwrap.wrap(para,86):
                    put(p,(55,y),line,fontsize=10.5,color=(.17,.22,.28)); y+=15
            y+=12
        else:
            key,caption=value
            p.insert_image(fitz.Rect(55,y,540,y+220),filename=str(figs[key])); y+=230
            for line in textwrap.wrap(caption,90):
                put(p,(55,y),line,fontsize=9,color=(.17,.22,.28)); y+=13
            y+=12
    assert y<790,(title,y)
    put(p,(55,814),f"General ML Classification SRS   |   {index+1}",fontsize=9,color=(.1,.21,.36))
pdf.save(OUT/"General_ML_SRS.pdf")
print(OUT.resolve())

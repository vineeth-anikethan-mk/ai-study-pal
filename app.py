import streamlit as st
from study_system import generate_schedule,generate_fill_blank,get_subjects,get_classes
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from io import BytesIO
st.title("AI Study Pal")
menu=st.sidebar.selectbox("Select Option",["Study Scheduler","Quiz System"])
subjects=get_subjects()
classes=get_classes()
if menu=="Study Scheduler":
    st.header("Study Schedule Generator")
    subject=st.selectbox("Subject",subjects)
    class_level=st.selectbox("Class",classes)
    hours=st.number_input("Total Study Hours",min_value=1.0)
    days=st.number_input("Number of Days",min_value=1)
    if st.button("Generate Schedule"):
        schedule=generate_schedule(subject,class_level,hours,days)
        if schedule is None:
            st.error("No data found")
        else:
            st.subheader("Generated Schedule")
            buffer=BytesIO()
            doc=SimpleDocTemplate(buffer)
            elements=[]
            styles=getSampleStyleSheet()
            elements.append(Paragraph("<b>Study Schedule</b>",styles["Title"]))
            elements.append(Spacer(1,0.3*inch))
            elements.append(Paragraph(f"Subject: {subject}",styles["Normal"]))
            elements.append(Paragraph(f"Class: {class_level}",styles["Normal"]))
            elements.append(Paragraph(f"Total Hours: {hours}",styles["Normal"]))
            elements.append(Paragraph(f"Days: {days}",styles["Normal"]))
            elements.append(Spacer(1,0.3*inch))
            for i,day in enumerate(schedule):
                st.write(f"Day {i+1}")
                elements.append(Paragraph(f"<b>Day {i+1}</b>",styles["Heading3"]))
                elements.append(Spacer(1,0.2*inch))
                for chapter,hr in day:
                    st.write(f"- {chapter} ({hr:.1f} hrs)")
                    elements.append(Paragraph(f"- {chapter} ({hr:.1f} hrs)",styles["Normal"]))
                elements.append(Spacer(1,0.3*inch))
            doc.build(elements)
            buffer.seek(0)
            st.download_button(label="Download Schedule as PDF",data=buffer,file_name="study_schedule.pdf",mime="application/pdf")
if menu=="Quiz System":
    st.header("Fill in the Blank Quiz")
    subject=st.selectbox("Subject",subjects,key="quizsub")
    class_level=st.selectbox("Class",classes,key="quizclass")
    if "question" not in st.session_state:
        st.session_state.question=None
        st.session_state.answer=None
    if st.button("Generate Question"):
        result=generate_fill_blank(subject,class_level)
        if result is None:
            st.error("No question available")
        else:
            st.session_state.question,st.session_state.answer=result
    if st.session_state.question:
        st.write(st.session_state.question)
        user_answer=st.text_input("Your Answer")
        if st.button("Submit Answer"):
            if user_answer.strip().lower()==st.session_state.answer.lower():
                st.success("Correct!")
            else:
                st.error(f"Wrong! Correct answer: {st.session_state.answer}")
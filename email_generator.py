import streamlit as st
from config import llm

st.set_page_config(page_title="Professional Email Generator")
st.title("Professional Email Generator")
sender = st.text_input("From")

receiver = st.text_input("To")

subject = st.text_input("Subject")

email_type=st.selectbox(
    "EMAIL TYPE",[
        "Professional",
        "Leave Request",
        "Meeting Request",
        "Job Application",
        "Apology",
        "Thank You"
    ]
)

purpose =st.text_area("PURPOSE",height=200)

if st.button("Generate Email"):
    if sender and receiver and subject and purpose:
        prompt = f""" 
You are a professional email writer.


Generate a professioanal {email_type} Email'


Requirements:
1. Add the subject.
2. Begin with an appropriate greeting.
3. Write clear and professional paragraphs.
4. Maintain a polite and respectful tone.
5. Do not include unnecessary information.
6. End with a suitable closing (Regards/Thank You).
7. Sign the email with the sender's name.
8. Return only the completed email.

Form:
{sender}

to:
{receiver}

Subject:
{subject}

purpose:
{purpose}

"""
        reponse =llm.invoke(prompt)

        st.subheader("Generated  Email")

        st.code(reponse.content)

    else:
        st.warning("Please fill all the fields.")




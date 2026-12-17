import streamlit as st
from pathlib import Path
import hashlib,os
import engine as e
st.set_page_config(page_title="SmartStudy",page_icon="📚")
s=st.session_state
st.markdown('<style>.block-container{padding-top:3.5rem;max-width:880px}h1{color:#143755} [data-testid="stSidebar"]{background:#edf5f4}</style>',unsafe_allow_html=True)
st.sidebar.title("Study materials")
f=st.sidebar.file_uploader("Choose a text PDF",type="pdf")
demo=Path(__file__).with_name('Networks.pdf').read_bytes()
st.sidebar.download_button('Download sample PDF',demo,'Networks.pdf')
cloud=st.sidebar.toggle('OpenAI answers',disabled=not os.getenv('OPENAI_API_KEY'))
st.sidebar.caption('When enabled, your question and up to three passages go to OpenAI. API charges may apply.' if os.getenv('OPENAI_API_KEY') else 'Local mode • No API key required')
data=f.getvalue() if f else demo
if len(data)>10000000: st.error('Choose a PDF under 10 MB.');st.stop()
key=hashlib.sha256(data).hexdigest()
if s.get('doc')!=key:
    try: rows=e.read(data)
    except Exception as ex:
        st.error(str(ex) if isinstance(ex,ValueError) else 'Unable to read this PDF.');st.stop()
    s.update(doc=key,rows=rows,miss=[],rounds=0,view='Home',score=None)
st.caption('SMARTSTUDY   /   EXAM PREPARATION')
st.title("Study your lecture notes")
st.write((f.name if f else 'Networks.pdf  ·  Sample notes')+'  ·  '+str(len(s.rows))+' passages')
with st.form('query'):
    q=st.text_input('Ask a question, request a quiz or review mistakes',placeholder='What is packet switching?')
    run=st.form_submit_button('Run study agent',type='primary')
a,b,c=st.columns(3)
start=a.button('New quiz',width='stretch')
review=b.button('Review mistakes',width='stretch')
notes=c.button('Browse notes',width='stretch')
if run or start or review or notes:
    s.view='Quiz' if start else 'Review' if review else 'Home' if notes else e.route(q)
    if s.view=='Search':
        s.hits=e.search(s.rows,q)
        s.answer=''
        if cloud and s.hits:
            try:s.answer=e.generate(q,s.hits)
            except Exception:s.answer='Generation unavailable. Showing original passages.'
    if s.view=='Quiz':
        s.rounds+=1
        s.score=None
        try:s.questions=e.quiz(s.rows,[x[2].lower() for x in s.miss],s.rounds)
        except ValueError as exc:s.questions=[];s.problem=str(exc)
st.divider()
if s.view=='Home':
    st.subheader('Lecture notes')
    for p,t in s.rows[:100]:st.write(f'**p. {p}**  {t}')
    if len(s.rows)>100:st.caption('Preview limited to the first 100 passages.')
elif s.view=='Search':
    st.subheader('Evidence from your PDF')
    if s.answer:st.write(s.answer)
    if not s.hits:st.warning('No matching passage. Try a term from your notes.')
    for p,t in s.hits:
        with st.container(border=True):st.caption(f'PAGE {p}');st.write(t)
elif s.view=='Quiz' and not s.questions:st.warning(s.problem)
elif s.view=='Quiz' and s.score is None:
    st.subheader('Practice quiz')
    with st.form(f'test{key}{s.rounds}'):
        answers=[st.radio(f'{n}. {d}',opts,index=None,key=f'{key}-{s.rounds}-{n}',horizontal=True) for n,(d,opts,*_) in enumerate(s.questions,1)]
        if st.form_submit_button('Check answers',type='primary'):
            try:
                s.score,s.miss=e.grade(s.questions,answers)
                s.answers=answers
                st.rerun()
            except ValueError as exc:st.warning(str(exc))
elif s.view=='Quiz':
    st.subheader(f'Your score   {s.score} / 3')
    for a,(_,_,term,p,t) in zip(s.answers,s.questions):
        (st.success if a==term else st.error)(f'Your choice: {a}  ·  Correct: {term}  ·  p. {p}')
else:
    st.subheader('Your review plan')
    if not s.miss:st.info('No missed terms to review. Start a new quiz.')
    for _,_,term,p,t in s.miss:
        st.write(f'**Revisit {term} on page {p}**')
        st.info(t)
    if s.miss:st.write('Explain each term from memory, then start a new quiz. Missed terms come first.')

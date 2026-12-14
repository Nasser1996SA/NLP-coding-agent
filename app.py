import streamlit as st
from model import load
from runner import agent
from retrieval import retrieve
st.set_page_config(page_title='AI Python Coding Agent',layout='wide')
st.title('AI Python Coding Agent')
st.caption('Generate • Test • Self-correct')
@st.cache_resource
def get_model(adapter): return load(adapter or None)
adapter=st.text_input('LoRA adapter path','adapter')
task=st.text_area('Programming task','Return True if an integer is even.')
name=st.text_input('Function name','is_even')
tests=st.text_area('Tests (one Python assertion per line)','assert is_even(4) == True\nassert is_even(7) == False\nassert is_even(0) == True')
use_docs = st.checkbox(
    'Use official Python documentation',
    value=True
)
if st.button('Generate & test'):
    try:
        with st.spinner('Generating and testing...'):
            augmented_task = task
            if use_docs:
                doc, source = retrieve(task)
                if doc:
                    with st.expander('Retrieved documentation'):
                        st.markdown(f'[Official source]({source})')
                        st.write(doc)
                    augmented_task += (
                        '\nReference documentation:\n' + doc
                    )
                else:
                    st.info('No documentation retrieved.')
            h=agent(get_model(adapter),augmented_task,name,tests.splitlines())
        st.metric('Retries',len(h)-1)
        for i,r in enumerate(h):
            with st.expander(f'Attempt {i+1}: '+('Passed' if r['passed'] else 'Failed'),expanded=True):
                st.code(r['code'],language='python'); st.write(r['error'] or 'All assertions completed')
    except Exception as e: st.error(str(e))

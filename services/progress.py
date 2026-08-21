import streamlit as st

def init_progress(module_ids):
    if "progress" not in st.session_state:
        st.session_state.progress = {
            mid: {"completed": False, "quiz_score": None} for mid in module_ids
        }
    for mid in module_ids:
        st.session_state.progress.setdefault(mid, {"completed": False, "quiz_score": None})

def set_quiz_score(module_id, score):
    st.session_state.progress[module_id]["quiz_score"] = score

def mark_complete(module_id, completed=True):
    st.session_state.progress[module_id]["completed"] = completed

def overall_completion():
    progress = st.session_state.progress
    if not progress:
        return 0
    return sum(1 for x in progress.values() if x["completed"]) / len(progress)

import streamlit as st
from services.progress import set_quiz_score

def render_quiz(module_id, questions):
    if not questions:
        st.info("Quiz content will be added when this module is developed.")
        return

    st.subheader("Knowledge check")
    st.caption("Choose one answer for each question, then submit the quiz.")

    answers = []
    for idx, q in enumerate(questions):
        choice = st.radio(
            f"{idx+1}. {q['question']}",
            options=list(range(len(q["choices"]))),
            format_func=lambda x, q=q: q["choices"][x],
            index=None,
            key=f"{module_id}_q_{idx}"
        )
        answers.append(choice)

    if st.button("Submit quiz", key=f"{module_id}_submit_quiz", type="primary"):
        if any(a is None for a in answers):
            st.warning("Answer every question before submitting.")
            return

        correct = sum(1 for a, q in zip(answers, questions) if a == q["answer"])
        score = round(100 * correct / len(questions))
        set_quiz_score(module_id, score)

        if score >= 80:
            st.success(f"Score: {score}% — strong grasp of the module.")
        elif score >= 60:
            st.warning(f"Score: {score}% — review the explanations below.")
        else:
            st.error(f"Score: {score}% — revisit the lesson and try again.")

        with st.expander("Review answers", expanded=True):
            for i, (a, q) in enumerate(zip(answers, questions), 1):
                ok = a == q["answer"]
                st.markdown(f"**{i}. {'✅' if ok else '❌'} {q['question']}**")
                st.write(q["explanation"])

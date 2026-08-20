import streamlit as st
from services.content_loader import load_course, load_module
from services.progress import init_progress, mark_complete, overall_completion
from components.lesson import render_section
from components.quiz import render_quiz
from components.tutor import render_tutor_placeholder

st.set_page_config(
    page_title="AI & Energy Management Crash Course",
    page_icon="⚡",
    layout="wide",
)

course = load_course()
module_ids = [m["id"] for m in course["modules"]]
init_progress(module_ids)

st.title(course["title"])
st.caption(f"{course['subtitle']} • Version {course['version']}")

with st.sidebar:
    st.header("Course")
    page = st.radio(
        "Navigate",
        ["Home"] + [f"{m['id'].upper()} · {m['title']}" for m in course["modules"]] + ["Glossary", "AI Tutor"]
    )
    st.divider()
    pct = overall_completion()
    st.progress(pct)
    st.caption(f"{round(pct*100)}% complete")
    st.caption("Progress is session-based in V1.")

if page == "Home":
    st.markdown(
        "This course examines how AI changes the operating model, economics and competitive landscape "
        "of energy and utility management — not simply how the technology works."
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Modules", len(course["modules"]))
    c2.metric("Estimated duration", course["estimated_hours"])
    c3.metric("Ready now", sum(1 for m in course["modules"] if m["status"] == "ready"))

    st.subheader("Learning path")
    for m in course["modules"]:
        status = "✅ Ready" if m["status"] == "ready" else "🧱 Placeholder"
        score = st.session_state.progress[m["id"]]["quiz_score"]
        completed = st.session_state.progress[m["id"]]["completed"]
        suffix = f" • Quiz {score}%" if score is not None else ""
        if completed:
            suffix += " • Completed"
        st.markdown(f"**{m['id'].upper()} — {m['title']}**  \
{status} • ~{m['estimated_minutes']} min{suffix}")

    st.subheader("Design principle")
    st.info(
        "The app shell is intentionally content-driven. Adding or revising modules primarily means editing JSON content files, "
        "not rebuilding navigation, quizzes, progress logic or page structure."
    )

elif page == "Glossary":
    st.header("Glossary")
    terms = {
        "Agentic AI": "AI systems that can pursue multi-step goals using models, tools, workflows and permissions.",
        "Deterministic control": "Explicit logic that should produce the same result for the same validated input.",
        "Generative AI": "Models that generate or interpret language, code, images and other content.",
        "LLM": "Large language model; a model trained to predict and generate language-like sequences.",
        "Machine learning": "Statistical models that learn patterns from data for prediction, classification or detection.",
        "System of record": "The authoritative application or database for a business object or transaction.",
        "Unstructured data": "Information that is not already organized into fixed database fields, such as PDFs, emails and contracts."
    }
    for term, definition in terms.items():
        with st.expander(term):
            st.write(definition)
    render_tutor_placeholder("the glossary")

elif page == "AI Tutor":
    st.header("AI Tutor")
    render_tutor_placeholder("the full course")
    st.markdown("#### Planned capabilities")
    st.markdown(
        "- Ground answers in approved course content\n"
        "- Explain concepts at executive or technical depth\n"
        "- Generate additional practice questions\n"
        "- Use learner quiz history and progress\n"
        "- Optionally retrieve current industry sources\n"
        "- Keep model/API credentials outside the content layer"
    )

else:
    module_label = page.split(" · ", 1)[0]
    module_id = module_label.lower()
    module = load_module(module_id)

    st.header(f"{module_id.upper()} — {module['title']}")
    if module.get("subtitle"):
        st.subheader(module["subtitle"])
    st.caption(f"Estimated time: {module.get('estimated_minutes', '—')} minutes")

    if module.get("status") != "ready":
        st.warning(
            "This module is intentionally a placeholder in V1. Its route, page structure, tutor slot and progress hooks already exist, "
            "so the content can be added later without changing the application architecture."
        )
        st.subheader("Planned learning objectives")
        for objective in module.get("objectives", []):
            st.markdown(f"- {objective}")
        render_tutor_placeholder(module["title"])
    else:
        st.subheader("Learning objectives")
        for objective in module.get("objectives", []):
            st.markdown(f"- {objective}")

        st.divider()
        for section in module.get("sections", []):
            render_section(section)
            st.divider()

        st.subheader("Key takeaways")
        for takeaway in module.get("takeaways", []):
            st.markdown(f"- {takeaway}")

        render_quiz(module_id, module.get("quiz", []))

        st.divider()
        render_tutor_placeholder(module["title"])

        completed = st.checkbox(
            "Mark this module complete",
            value=st.session_state.progress[module_id]["completed"],
            key=f"{module_id}_complete"
        )
        mark_complete(module_id, completed)

        if module.get("next_module_teaser"):
            st.success(module["next_module_teaser"])

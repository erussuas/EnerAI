# AI & the Future of Energy and Utility Management — V1

A modular Streamlit crash course for energy, utility-management, procurement, sustainability and advisory professionals.

## What V1 includes

- Stable Streamlit application shell
- Eight-module course navigation
- Fully developed Module 1
- Placeholder pages for Modules 2–8
- Reusable quiz engine with immediate feedback
- Session-based progress tracking
- Reflection prompts
- Glossary
- AI Tutor placeholders at module and course level
- Content stored separately from application code

## Architecture

```text
ai_energy_crash_course_v1/
├── app.py
├── requirements.txt
├── README.md
├── content/
│   ├── course.json
│   └── modules/
│       ├── m1.json
│       ├── m2.json
│       └── ...
├── components/
│   ├── lesson.py
│   ├── quiz.py
│   └── tutor.py
└── services/
    ├── content_loader.py
    └── progress.py
```

The key design principle is **content/configuration over hard-coded pages**. The Streamlit shell reads the course manifest and module JSON files dynamically. As modules evolve, most changes happen inside `/content`, not in `app.py`.

## Run locally

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository.
2. Upload the contents of this folder to the repository root.
3. In Streamlit Community Cloud, create a new app and select the repository.
4. Set the main file path to `app.py`.
5. Deploy.

## How to develop the next module

1. Open `content/modules/m2.json`.
2. Set `"status": "ready"`.
3. Add objectives, sections, quiz questions and takeaways using the same schema as `m1.json`.
4. No changes to navigation or quiz code are required.

## Future AI Tutor architecture

The V1 UI intentionally contains tutor placeholders, while model integration is kept out of the content layer. A later version can add:

- `services/tutor.py` for model/provider abstraction
- Retrieval over module content
- Optional web/source retrieval
- Learner-context injection
- API credentials through Streamlit Secrets
- Guardrails and source citations
- Separate provider configuration so the app is not locked to one model vendor

## Recommended V2 improvements

- Develop Module 2
- Persist progress using a lightweight database or user login
- Add scenario-based scored exercises
- Add diagrams and architecture visuals
- Add a downloadable course workbook
- Add citations and a curated reading library
- Add administrator/content-editor tooling

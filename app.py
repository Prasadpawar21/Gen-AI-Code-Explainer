# import streamlit as st
# from src.prompts import get_prompt
# from src.groq_client import get_explanation

# # Page Config
# st.set_page_config(page_title="AI Code Explainer", layout="wide")

# # Custom CSS
# with open("assets/styles.css") as f:
#     st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# # Header
# st.title("🧠 AI Code Explainer")
# st.markdown("Paste your code and get AI-powered explanations instantly.")

# # Layout
# col1, col2 = st.columns(2)

# with col1:
#     code_input = st.text_area("Paste your code here:", height=400)

#     mode = st.selectbox(
#         "Select Mode",
#         ["Beginner", "Detailed", "Bugs", "Optimize"]
#     )

#     if st.button("🚀 Explain Code"):
#         if code_input.strip() == "":
#             st.warning("Please enter some code.")
#         else:
#             prompt = get_prompt(code_input, mode)
#             explanation = get_explanation(prompt)

#             st.session_state["output"] = explanation

# with col2:
#     st.subheader("💡 Explanation")

#     if "output" in st.session_state:
#         st.write(st.session_state["output"])
#     else:
#         st.info("Your explanation will appear here.")


import streamlit as st
from src.prompts import get_prompt
from src.groq_client import get_explanation

# ── Page Config ─────────────────────────────────────────────
st.set_page_config(
    page_title="AI Code Explainer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ───────────────────────────────────────────────
with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ── Mode Metadata ────────────────────────────────────────────
MODE_META = {
    "Beginner": {
        "icon": "🟢",
        "tag": "beginner",
        "desc": "Plain-English walkthrough, no jargon",
    },
    "Detailed": {
        "icon": "🔵",
        "tag": "detailed",
        "desc": "Deep-dive with logic & patterns",
    },
    "Bugs": {
        "icon": "🔴",
        "tag": "bugs",
        "desc": "Spot errors, edge cases & pitfalls",
    },
    "Optimize": {
        "icon": "🟣",
        "tag": "optimize",
        "desc": "Performance & refactor suggestions",
    },
}

# ── Header ───────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero-header">
        <span class="hero-badge">⬡ AI-Powered &nbsp;·&nbsp; v1.0</span>
    </div>
    """,
    unsafe_allow_html=True,
)

st.title("🧠 AI Code Explainer")
st.markdown(
    "Paste any snippet — get instant, context-aware explanations tailored to your level."
)

st.markdown("<br>", unsafe_allow_html=True)

# ── Mode Chips (decorative) ──────────────────────────────────
chips_html = '<div class="mode-chips">'
for label, meta in MODE_META.items():
    chips_html += (
        f'<span class="mode-chip {meta["tag"]}">'
        f'{meta["icon"]} {label}</span>'
    )
chips_html += "</div>"
st.markdown(chips_html, unsafe_allow_html=True)

# ── Layout ───────────────────────────────────────────────────
col1, col2 = st.columns([1, 1], gap="large")

# ── LEFT: Input Panel ────────────────────────────────────────
with col1:
    st.markdown("#### 📋 Your Code")

    code_input = st.text_area(
        label="Code Input",
        placeholder="# Paste your Python, JS, Go, Rust… anything here\ndef mystery(n):\n    return n * (n + 1) // 2",
        height=380,
        label_visibility="collapsed",
    )

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    mode = st.selectbox(
        label="Explanation Mode",
        options=list(MODE_META.keys()),
        format_func=lambda m: f"{MODE_META[m]['icon']}  {m} — {MODE_META[m]['desc']}",
    )

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    run_btn = st.button("🚀 Explain Code", use_container_width=True)

    if run_btn:
        if not code_input.strip():
            st.warning("⚠️  Please paste some code before running.")
        else:
            with st.spinner("Analysing your code…"):
                prompt = get_prompt(code_input, mode)
                explanation = get_explanation(prompt)
            st.session_state["output"] = explanation
            st.session_state["active_mode"] = mode

# ── RIGHT: Output Panel ───────────────────────────────────────
with col2:
    active_mode = st.session_state.get("active_mode", None)

    if active_mode:
        meta = MODE_META[active_mode]
        st.markdown(
            f"#### {meta['icon']} {active_mode} Explanation",
        )
    else:
        st.markdown("#### 💡 Explanation")

    # Outer styled container
    st.markdown('<div class="output-container">', unsafe_allow_html=True)

    if "output" in st.session_state:
        st.markdown(st.session_state["output"])
    else:
        st.info(
            "🔍  Your explanation will appear here.\n\n"
            "Choose a mode, paste your code, and hit **Explain Code**."
        )

    st.markdown("</div>", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    """
    <div style="text-align:center; font-family:'JetBrains Mono',monospace;
                font-size:0.7rem; color:#484f58; letter-spacing:0.08em;">
        AI CODE EXPLAINER &nbsp;·&nbsp; POWERED BY GROQ &nbsp;·&nbsp;
        <span style="color:#00e5ff66;">Built with Streamlit</span>
    </div>
    """,
    unsafe_allow_html=True,
)
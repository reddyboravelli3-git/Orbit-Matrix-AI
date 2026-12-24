
import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(
    page_title="OrbitMatrix AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #07111f, #101d35);
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background-color: #0c192c;
}

h1 {
    color: #46b8ff !important;
    font-size: 42px !important;
}

h2, h3 {
    color: #70c9ff !important;
}

.metric-card {
    background: #142641;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #24476c;
    text-align: center;
}

.metric-number {
    font-size: 28px;
    font-weight: bold;
    color: #42baff;
}

.metric-label {
    color: #b7c8df;
    font-size: 14px;
}

.hero {
    background: linear-gradient(120deg, #102e52, #17213e);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #28517c;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🚀 ORBITMATRIX")
    st.caption("MATHEMATICAL SPACE INTELLIGENCE")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("""
    - 🏠 Dashboard
    - 🛰️ Satellite Simulator
    - 🔢 Matrix Explorer
    - 📐 Vector Transformation
    - 🤖 AI Math Assistant
    """)

    st.divider()
    st.caption("Version 1.0.0")

# ---------------- HEADER ----------------

st.title("🚀 ORBITMATRIX AI")

st.markdown(
    "### Where Mathematics Meets Space Technology"
)

st.markdown("""
<div class="hero">
<h2>Explore the Mathematics of Space</h2>
<p>
An interactive mathematical platform that demonstrates
how linear algebra, matrices and vectors are applied
in satellite orientation and coordinate transformations.
</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------- METRICS ----------------

st.subheader("System Overview")

c1, c2, c3, c4 = st.columns(4)

metrics = [
    ("05", "Learning Modules"),
    ("3D", "Simulation Space"),
    ("2D / 3D", "Matrix Dimensions"),
    ("LIVE", "Interactive System")
]

for col, (number, label) in zip(
    [c1, c2, c3, c4], metrics
):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-number">{number}</div>
            <div class="metric-label">{label}</div>
        </div>
        """, unsafe_allow_html=True)

st.write("")
st.divider()

# ---------------- MATHEMATICAL CONCEPTS ----------------

st.subheader("Core Mathematical Concepts")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🔢 Matrices")
    st.write(
        "Explore matrix operations, determinants, "
        "inverse matrices and transformations."
    )

with col2:
    st.markdown("### 📐 Vectors")
    st.write(
        "Understand vector spaces, coordinate systems "
        "and geometric transformations."
    )

with col3:
    st.markdown("### 🛰️ Rotation")
    st.write(
        "Explore how rotation matrices control "
        "satellite orientation in three dimensions."
    )

st.divider()

# ---------------- SAMPLE MATRIX ----------------

st.subheader("Live Mathematical Preview")

matrix = np.array([
    [2, 1, 0],
    [1, 3, 2],
    [0, 2, 4]
])

left, right = st.columns(2)

with left:
    st.markdown("#### Sample 3 × 3 Matrix")
    st.latex(
        r"\begin{bmatrix}"
        r"2 & 1 & 0 \\"
        r"1 & 3 & 2 \\"
        r"0 & 2 & 4"
        r"\end{bmatrix}"
    )

with right:
    st.markdown("#### Matrix Properties")
    st.metric("Determinant", f"{np.linalg.det(matrix):.2f}")
    st.metric("Rank", str(np.linalg.matrix_rank(matrix)))

st.divider()

# ---------------- FOOTER ----------------

st.markdown(
    "<center>ORBITMATRIX AI | Mathematics Meets Space Technology</center>",
    unsafe_allow_html=True
)
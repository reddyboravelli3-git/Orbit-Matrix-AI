
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="OrbitMatrix AI",
    page_icon="🚀",
    layout="wide"
)

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
PAGES_DIR = BASE_DIR / "pages"

# Custom styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #06101F, #102544);
    color: white;
}

h1, h2, h3 {
    color: #55BFFF !important;
}

.module-card {
    background: linear-gradient(135deg, #102B4C, #14233D);
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #24527D;
    min-height: 170px;
    margin-bottom: 12px;
}

.module-card h3 {
    color: #65C8FF !important;
}
</style>
""", unsafe_allow_html=True)


# Header
st.title("🚀 ORBITMATRIX AI")
st.subheader("Where Mathematics Meets Space Technology")

st.write("""
An interactive mathematical platform demonstrating the applications
of linear algebra, matrices, vectors and transformations in space technology.
""")

st.divider()


# Platform Overview
st.header("📊 Platform Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Mathematical Modules", "5")
c2.metric("Rotation Axes", "3")
c3.metric("Dimensions", "2D / 3D")
c4.metric("Simulation Engine", "Three.js")

st.divider()


# Module Information
st.header("🧮 Explore Mathematical Modules")

modules = [
    {
        "title": "📐 Matrix Explorer",
        "description": "Explore determinants, inverses, rank and eigenvalues.",
        "file": "3_Matrix_Explorer.py"
    },
    {
        "title": "🔄 Vector Transformation",
        "description": "Explore rotation, scaling and translation.",
        "file": "4_Vector_Transformation.py"
    },
    {
        "title": "🤖 AI Mathematics Calculator",
        "description": "Solve equations, derivatives and integrals.",
        "file": "5_AI_Mathematics_Calculator.py"
    },
    {
        "title": "➡️ Vector Operations",
        "description": "Calculate dot products, cross products and vector magnitudes.",
        "file": "vector_operations.py"
    },
    {
        "title": "🔢 Matrix Operations",
        "description": "Perform matrix addition, subtraction and multiplication.",
        "file": "matrix_operations.py"
    },
    {
        "title": "🛰️ Satellite Simulator",
        "description": "Explore satellite orientation and orbital movement.",
        "file": "2_satellite_simulator.py"
    }
]


# Display Module Cards
for i in range(0, len(modules), 2):

    col1, col2 = st.columns(2)

    for col, module in zip([col1, col2], modules[i:i+2]):

        with col:

            st.markdown(
                f"""
                <div class="module-card">
                    <h3>{module['title']}</h3>
                    <p>{module['description']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            file_path = PAGES_DIR / module["file"]

            if file_path.is_file():

                relative_path = file_path.relative_to(
                    BASE_DIR
                ).as_posix()

                st.page_link(
                    relative_path,
                    label="Open Module →",
                    icon="🚀"
                )

            else:
                st.error(
                    f"Missing file: pages/{module['file']}"
                )


# Mathematical Applications
st.divider()

st.header("🌌 Mathematical Applications")

a, b, c = st.columns(3)

with a:
    st.subheader("🛰️ Satellite Orientation")
    st.write(
        "Rotation matrices control satellite orientation."
    )

with b:
    st.subheader("🌍 Coordinate Systems")
    st.write(
        "Vectors represent positions and directions in 3D space."
    )

with c:
    st.subheader("🚀 Orbital Mechanics")
    st.write(
        "Mathematical models describe orbital trajectories."
    )


# Module Status
st.divider()

st.header("⚙️ Module Status")

for module in modules:

    exists = (PAGES_DIR / module["file"]).is_file()

    if exists:
        st.success(
            f"{module['title']} — Available"
        )
    else:
        st.warning(
            f"{module['title']} — File not created yet"
        )


# Footer
st.divider()

st.markdown("""
<div style="text-align:center;padding:20px;">
    <h3>🚀 ORBITMATRIX AI</h3>
    <p>Mathematics • Linear Algebra • AI • Space Technology</p>
</div>
""", unsafe_allow_html=True)

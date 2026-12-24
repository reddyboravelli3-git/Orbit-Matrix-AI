
import streamlit as st
import numpy as np

st.set_page_config(
    page_title="Vector Operations | OrbitMatrix AI",
    page_icon="➡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {background:#071426;color:#EAF4FF;}
h1,h2,h3 {color:#55BFFF !important;}
div[data-testid="stMetric"] {
    background:#112743;
    padding:15px;
    border-radius:12px;
}
</style>
""", unsafe_allow_html=True)

st.title("➡️ Vector Operations")

st.write(
    "Perform mathematical operations on vectors "
    "and understand their geometric properties."
)

st.divider()

dimension = st.selectbox(
    "Vector Dimension",
    [2, 3]
)

st.header("Enter Vector A")

cols = st.columns(dimension)

A = []

for i in range(dimension):

    with cols[i]:

        A.append(
            st.number_input(
                f"A - {['X','Y','Z'][i]}",
                value=float(i + 1),
                key=f"va_{dimension}_{i}"
            )
        )

st.header("Enter Vector B")

cols = st.columns(dimension)

B = []

for i in range(dimension):

    with cols[i]:

        B.append(
            st.number_input(
                f"B - {['X','Y','Z'][i]}",
                value=float((i + 1) * 2),
                key=f"vb_{dimension}_{i}"
            )
        )

A = np.array(A, dtype=float)

B = np.array(B, dtype=float)

st.divider()

operation = st.selectbox(
    "Select Operation",
    [
        "Addition",
        "Subtraction",
        "Dot Product",
        "Cross Product",
        "Magnitude",
        "Angle Between Vectors",
        "Distance Between Vectors",
        "Unit Vectors"
    ]
)

st.subheader("Calculation Result")

if operation == "Addition":

    result = A + B

    st.write("A + B")

    st.code(str(result))

elif operation == "Subtraction":

    result = A - B

    st.write("A - B")

    st.code(str(result))

elif operation == "Dot Product":

    result = np.dot(A, B)

    st.metric("Dot Product", f"{result:.4f}")

elif operation == "Cross Product":

    if dimension == 2:

        result = A[0] * B[1] - A[1] * B[0]

        st.metric("2D Scalar Cross Product", f"{result:.4f}")

    else:

        result = np.cross(A, B)

        st.code(str(result))

elif operation == "Magnitude":

    st.write("Magnitude of A")

    st.metric(
        "||A||",
        f"{np.linalg.norm(A):.4f}"
    )

    st.write("Magnitude of B")

    st.metric(
        "||B||",
        f"{np.linalg.norm(B):.4f}"
    )

elif operation == "Angle Between Vectors":

    denominator = (
        np.linalg.norm(A) *
        np.linalg.norm(B)
    )

    if np.isclose(denominator, 0):

        st.error("Angle is undefined for a zero vector.")

    else:

        cosine = np.dot(A, B) / denominator

        angle = np.degrees(
            np.arccos(np.clip(cosine, -1, 1))
        )

        st.metric("Angle", f"{angle:.4f}°")

elif operation == "Distance Between Vectors":

    distance = np.linalg.norm(A - B)

    st.metric("Distance", f"{distance:.4f}")

elif operation == "Unit Vectors":

    if np.isclose(np.linalg.norm(A), 0) or np.isclose(np.linalg.norm(B), 0):

        st.error("A zero vector has no unit vector.")

    else:

        unit_A = A / np.linalg.norm(A)

        unit_B = B / np.linalg.norm(B)

        st.write("Unit Vector A")

        st.code(str(unit_A))

        st.write("Unit Vector B")

        st.code(str(unit_B))

st.divider()

st.header("📖 Important Vector Formulas")

with st.expander("View formulas"):

    st.latex(r"A+B=(a_1+b_1,\ a_2+b_2)")

    st.latex(r"A\cdot B=|A||B|\cos\theta")

    st.latex(r"|A|=\sqrt{a_1^2+a_2^2+a_3^2}")

    st.latex(r"\cos\theta=\frac{A\cdot B}{|A||B|}")

st.success("Vector operations module is ready.")

st.caption("ORBITMATRIX AI | VECTOR MATHEMATICS")


import streamlit as st
import numpy as np

st.set_page_config(
    page_title="Vector Operations | OrbitMatrix AI",
    page_icon="➡️",
    layout="wide"
)

st.title("➡️ Vector Operations")
st.write("Perform mathematical operations on 2D and 3D vectors.")

st.divider()

dimension = st.selectbox("Select Vector Dimension", [2, 3])

st.subheader("Enter Vector Values")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Vector A")
    a = [
        st.number_input(f"A[{i+1}]", value=float(i + 1), key=f"a_{i}")
        for i in range(dimension)
    ]

with col2:
    st.markdown("### Vector B")
    b = [
        st.number_input(f"B[{i+1}]", value=float(i + 2), key=f"b_{i}")
        for i in range(dimension)
    ]

A = np.array(a, dtype=float)
B = np.array(b, dtype=float)

st.divider()

operation = st.selectbox(
    "Choose Operation",
    [
        "Addition",
        "Subtraction",
        "Dot Product",
        "Cross Product",
        "Magnitude",
        "Angle Between Vectors",
        "Distance",
        "Unit Vectors"
    ]
)

if st.button("Calculate", type="primary", use_container_width=True):
    st.subheader("Calculation Result")

    if operation == "Addition":
        result = A + B
        st.success(f"A + B = {result}")

    elif operation == "Subtraction":
        result = A - B
        st.success(f"A - B = {result}")

    elif operation == "Dot Product":
        result = np.dot(A, B)
        st.success(f"A · B = {result}")

    elif operation == "Cross Product":
        if dimension == 3:
            result = np.cross(A, B)
            st.success(f"A × B = {result}")
        else:
            result = A[0] * B[1] - A[1] * B[0]
            st.success(f"2D Scalar Cross Product = {result}")

    elif operation == "Magnitude":
        st.write(f"Magnitude of A: **{np.linalg.norm(A):.4f}**")
        st.write(f"Magnitude of B: **{np.linalg.norm(B):.4f}**")

    elif operation == "Angle Between Vectors":
        denominator = np.linalg.norm(A) * np.linalg.norm(B)

        if denominator == 0:
            st.error("Angle is undefined for a zero vector.")
        else:
            cosine = np.clip(np.dot(A, B) / denominator, -1, 1)
            angle = np.degrees(np.arccos(cosine))
            st.success(f"Angle = {angle:.4f}°")

    elif operation == "Distance":
        result = np.linalg.norm(A - B)
        st.success(f"Distance between A and B = {result:.4f}")

    elif operation == "Unit Vectors":
        mag_a = np.linalg.norm(A)
        mag_b = np.linalg.norm(B)

        if mag_a == 0 or mag_b == 0:
            st.error("A zero vector does not have a unit vector.")
        else:
            st.write("Unit Vector A:")
            st.code(np.array2string(A / mag_a, precision=4))
            st.write("Unit Vector B:")
            st.code(np.array2string(B / mag_b, precision=4))

st.divider()

st.subheader("Vector Formula Reference")

formulas = {
    "Addition": "A + B = [a1+b1, a2+b2, ...]",
    "Subtraction": "A - B = [a1-b1, a2-b2, ...]",
    "Dot Product": "A · B = |A||B| cos θ",
    "Cross Product": "A × B = |A||B| sin θ n̂",
    "Magnitude": "|A| = √(a1² + a2² + ...)",
    "Distance": "d(A,B) = |A-B|",
    "Unit Vector": "Â = A / |A|",
    "Angle": "θ = cos⁻¹((A · B)/(|A||B|))"
}

for name, formula in formulas.items():
    with st.expander(name):
        st.latex(formula)

st.caption("OrbitMatrix AI | Vector Mathematics Engine")

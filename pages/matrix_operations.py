
import streamlit as st
import numpy as np

st.set_page_config(
    page_title="Matrix Operations | OrbitMatrix AI",
    page_icon="🔢",
    layout="wide"
)

st.title("🔢 Matrix Operations")
st.write("Explore fundamental matrix calculations using NumPy.")

st.divider()

dimension = st.selectbox("Select Matrix Size", [2, 3])

st.subheader("Enter Matrix Values")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Matrix A")
    A = np.array([
        [
            st.number_input(
                f"A[{i+1},{j+1}]",
                value=float(1 if i == j else i + j + 1),
                key=f"matrix_a_{i}_{j}"
            )
            for j in range(dimension)
        ]
        for i in range(dimension)
    ])

with col2:
    st.markdown("### Matrix B")
    B = np.array([
        [
            st.number_input(
                f"B[{i+1},{j+1}]",
                value=float(2 if i == j else i + j + 2),
                key=f"matrix_b_{i}_{j}"
            )
            for j in range(dimension)
        ]
        for i in range(dimension)
    ])

st.divider()

operation = st.selectbox(
    "Choose Matrix Operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Transpose",
        "Determinant",
        "Inverse",
        "Rank"
    ]
)

if st.button("Calculate", type="primary", use_container_width=True):
    st.subheader("Calculation Result")

    try:
        if operation == "Addition":
            result = A + B
            st.write("A + B")
            st.code(np.array2string(result, precision=4))

        elif operation == "Subtraction":
            result = A - B
            st.write("A - B")
            st.code(np.array2string(result, precision=4))

        elif operation == "Multiplication":
            result = A @ B
            st.write("A × B")
            st.code(np.array2string(result, precision=4))

        elif operation == "Transpose":
            result = A.T
            st.write("Transpose of A")
            st.code(np.array2string(result, precision=4))

        elif operation == "Determinant":
            result = np.linalg.det(A)
            st.success(f"Determinant = {result:.6f}")

        elif operation == "Inverse":
            if np.isclose(np.linalg.det(A), 0):
                st.error("This matrix is singular and has no inverse.")
            else:
                result = np.linalg.inv(A)
                st.write("Inverse of A")
                st.code(np.array2string(result, precision=4))

        elif operation == "Rank":
            result = np.linalg.matrix_rank(A)
            st.success(f"Rank of Matrix A = {result}")

    except np.linalg.LinAlgError as error:
        st.error(f"Calculation error: {error}")

st.divider()

st.subheader("Matrix Formula Reference")

formulas = {
    "Addition": "A + B = [aᵢⱼ + bᵢⱼ]",
    "Subtraction": "A - B = [aᵢⱼ - bᵢⱼ]",
    "Multiplication": "Cᵢⱼ = Σ aᵢₖ bₖⱼ",
    "Transpose": "(Aᵀ)ᵢⱼ = Aⱼᵢ",
    "Determinant": "|A| = ad - bc (for 2 × 2)",
    "Inverse": "A⁻¹ = adj(A) / det(A)",
    "Rank": "Rank = Number of linearly independent rows or columns"
}

for name, formula in formulas.items():
    with st.expander(name):
        st.latex(formula)

st.caption("OrbitMatrix AI | Matrix Mathematics Engine")

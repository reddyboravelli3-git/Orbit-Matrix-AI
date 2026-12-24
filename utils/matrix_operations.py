
import streamlit as st
import numpy as np

st.set_page_config(
    page_title="Matrix Operations | OrbitMatrix AI",
    page_icon="🔢",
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

st.title("🔢 Matrix Operations")

st.write(
    "Perform different matrix calculations "
    "using numerical linear algebra."
)

st.divider()

size = st.selectbox(
    "Select Matrix Dimension",
    ["2 × 2", "3 × 3"]
)

n = 2 if size == "2 × 2" else 3

def matrix_input(name, prefix):

    st.subheader(name)

    values = []

    for i in range(n):

        cols = st.columns(n)

        row = []

        for j in range(n):

            with cols[j]:

                value = st.number_input(
                    f"{prefix}[{i+1},{j+1}]",
                    value=float(
                        1 if i == j else 0
                    ),
                    key=f"{prefix}_{n}_{i}_{j}"
                )

                row.append(value)

        values.append(row)

    return np.array(values, dtype=float)

A = matrix_input("Matrix A", "A")

st.divider()

B = matrix_input("Matrix B", "B")

st.divider()

st.header("Select Matrix Operation")

operation = st.selectbox(
    "Choose Operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Transpose of A",
        "Transpose of B",
        "Determinant of A",
        "Determinant of B",
        "Inverse of A",
        "Inverse of B",
        "Rank of A",
        "Rank of B"
    ]
)

if st.button("Calculate Matrix Operation", type="primary"):

    try:

        st.subheader("Result")

        if operation == "Addition":

            result = A + B

            st.code(str(result))

        elif operation == "Subtraction":

            result = A - B

            st.code(str(result))

        elif operation == "Multiplication":

            result = A @ B

            st.code(str(result))

        elif operation == "Transpose of A":

            result = A.T

            st.code(str(result))

        elif operation == "Transpose of B":

            result = B.T

            st.code(str(result))

        elif operation == "Determinant of A":

            result = np.linalg.det(A)

            st.metric("Determinant of A", f"{result:.5f}")

        elif operation == "Determinant of B":

            result = np.linalg.det(B)

            st.metric("Determinant of B", f"{result:.5f}")

        elif operation == "Inverse of A":

            if np.isclose(np.linalg.det(A), 0):

                st.error("Matrix A is singular. Inverse does not exist.")

            else:

                result = np.linalg.inv(A)

                st.code(
                    np.array2string(
                        result,
                        precision=4
                    )
                )

        elif operation == "Inverse of B":

            if np.isclose(np.linalg.det(B), 0):

                st.error("Matrix B is singular. Inverse does not exist.")

            else:

                result = np.linalg.inv(B)

                st.code(
                    np.array2string(
                        result,
                        precision=4
                    )
                )

        elif operation == "Rank of A":

            st.metric(
                "Rank of A",
                str(np.linalg.matrix_rank(A))
            )

        elif operation == "Rank of B":

            st.metric(
                "Rank of B",
                str(np.linalg.matrix_rank(B))
            )

        st.success("Matrix calculation completed.")

    except Exception as e:

        st.error(f"Calculation failed: {e}")

st.divider()

st.header("📚 Matrix Formula Library")

with st.expander("View formulas"):

    st.latex(r"(A+B)_{ij}=A_{ij}+B_{ij}")

    st.latex(r"(AB)_{ij}=\sum_k A_{ik}B_{kj}")

    st.latex(r"(A^T)_{ij}=A_{ji}")

    st.latex(r"A^{-1}=\frac{1}{\det(A)}\operatorname{adj}(A)")

st.caption("ORBITMATRIX AI | MATRIX OPERATIONS")

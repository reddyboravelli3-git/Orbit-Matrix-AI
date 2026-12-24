
import streamlit as st
import numpy as np

st.set_page_config(
    page_title="Matrix Explorer | OrbitMatrix AI",
    page_icon="📐",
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
    border:1px solid #24527D;
}
</style>
""", unsafe_allow_html=True)

st.title("📐 Matrix Explorer")
st.write("Explore the mathematical properties of matrices.")

st.divider()

size = st.selectbox(
    "Select Matrix Size",
    [2, 3]
)

st.subheader(f"Enter Your {size} × {size} Matrix")

matrix_values = []

for i in range(size):

    cols = st.columns(size)

    row = []

    for j in range(size):

        with cols[j]:

            value = st.number_input(
                f"Element [{i+1},{j+1}]",
                value=float(1 if i == j else 0),
                key=f"explorer_{size}_{i}_{j}"
            )

            row.append(value)

    matrix_values.append(row)

A = np.array(matrix_values, dtype=float)

st.divider()

st.subheader("Your Matrix")

st.code(
    np.array2string(A, precision=3),
    language="text"
)

st.subheader("Matrix Properties")

c1, c2, c3 = st.columns(3)

det = np.linalg.det(A)
rank = np.linalg.matrix_rank(A)

c1.metric("Determinant", f"{det:.4f}")
c2.metric("Rank", str(rank))
c3.metric(
    "Invertible",
    "Yes" if not np.isclose(det, 0) else "No"
)

st.divider()

operation = st.selectbox(
    "Choose a Matrix Operation",
    [
        "Transpose",
        "Inverse",
        "Eigenvalues",
        "Eigenvectors",
        "Characteristic Polynomial"
    ]
)

if st.button("Calculate", type="primary"):

    try:

        if operation == "Transpose":

            result = A.T

            st.success("Transpose calculated successfully.")

            st.code(str(result))

        elif operation == "Inverse":

            if np.isclose(det, 0):
                st.error("Inverse does not exist because determinant is zero.")
            else:

                result = np.linalg.inv(A)

                st.success("Inverse calculated successfully.")

                st.code(
                    np.array2string(
                        result,
                        precision=4
                    )
                )

        elif operation == "Eigenvalues":

            values = np.linalg.eigvals(A)

            st.success("Eigenvalues calculated.")

            st.write(values)

        elif operation == "Eigenvectors":

            values, vectors = np.linalg.eig(A)

            st.write("Eigenvalues")

            st.write(values)

            st.write("Corresponding Eigenvectors")

            st.code(
                np.array2string(
                    vectors,
                    precision=4
                )
            )

        elif operation == "Characteristic Polynomial":

            import sympy as sp

            x = sp.symbols("x")

            M = sp.Matrix(A.tolist())

            polynomial = M.charpoly(x).as_expr()

            st.success("Characteristic polynomial calculated.")

            st.latex(sp.latex(polynomial))

    except Exception as e:

        st.error(f"Calculation error: {e}")

st.divider()

st.info(
    "A matrix is invertible if and only if its determinant is non-zero."
)

st.caption("ORBITMATRIX AI | MATRIX EXPLORER")

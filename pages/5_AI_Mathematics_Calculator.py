
import streamlit as st
import sympy as sp

st.set_page_config(
    page_title="AI Mathematics Calculator | OrbitMatrix AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {background:#071426;color:#EAF4FF;}
h1,h2,h3 {color:#55BFFF !important;}
.result {
    background:#112743;
    padding:20px;
    border:1px solid #24527D;
    border-radius:12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 AI Mathematics Calculator")

st.write(
    "Solve mathematical problems using symbolic computation "
    "and explore the underlying mathematical concepts."
)

st.divider()

x, y, z = sp.symbols("x y z")

operation = st.selectbox(
    "Select Mathematical Operation",
    [
        "Simplification",
        "Equation Solver",
        "Differentiation",
        "Integration",
        "Expansion",
        "Factorization",
        "Trigonometry"
    ]
)

st.subheader("Enter Your Mathematical Expression")

if operation == "Equation Solver":

    expression = st.text_input(
        "Enter equation",
        value="x**2 - 5*x + 6 = 0"
    )

else:

    expression = st.text_input(
        "Enter expression",
        value="x**2 + 2*x + 1"
    )

st.caption(
    "Use ** for powers, for example x**2. "
    "Use * for multiplication."
)

variable_name = st.selectbox(
    "Select Variable",
    ["x", "y", "z"]
)

variable = {
    "x": x,
    "y": y,
    "z": z
}[variable_name]

st.divider()

if st.button("🚀 Solve Mathematics Problem", type="primary"):

    try:

        if not expression.strip():
            st.warning("Please enter a mathematical expression.")
            st.stop()

        st.header("📘 Solution")

        st.markdown("### Step 1: Input")

        st.code(expression)

        if operation == "Equation Solver":

            if "=" not in expression:
                st.error("Please enter an equation using =.")
                st.stop()

            left, right = expression.split("=", 1)

            equation = (
                sp.sympify(left) -
                sp.sympify(right)
            )

            st.markdown("### Step 2: Rearrange the equation")

            st.latex(sp.latex(equation) + " = 0")

            st.markdown("### Step 3: Solve")

            answer = sp.solve(equation, variable)

            st.markdown("### Final Answer")

            if answer:

                for i, item in enumerate(answer, 1):

                    st.latex(
                        f"{variable_name}_{i} = {sp.latex(item)}"
                    )

                st.success("Equation solved successfully.")

            else:

                st.info("No symbolic solutions were found.")

        else:

            expr = sp.sympify(expression)

            st.markdown("### Step 2: Mathematical Expression")

            st.latex(sp.latex(expr))

            if operation == "Simplification":

                answer = sp.simplify(expr)

                st.markdown("### Step 3: Simplification")

                st.latex(sp.latex(answer))

            elif operation == "Differentiation":

                answer = sp.diff(expr, variable)

                st.markdown("### Step 3: Apply Differentiation")

                st.write(
                    "Using the power rule and differentiation rules:"
                )

                st.latex(
                    r"\frac{d}{dx}(x^n)=nx^{n-1}"
                )

                st.markdown("### Final Answer")

                st.latex(
                    r"\frac{d}{d" +
                    variable_name +
                    r"}(" +
                    sp.latex(expr) +
                    r") = " +
                    sp.latex(answer)
                )

            elif operation == "Integration":

                answer = sp.integrate(expr, variable)

                st.markdown("### Step 3: Apply Integration")

                st.write(
                    "Using standard integration rules:"
                )

                st.latex(
                    r"\int x^n dx = \frac{x^{n+1}}{n+1}+C"
                )

                st.markdown("### Final Answer")

                st.latex(
                    r"\int " +
                    sp.latex(expr) +
                    r"\,d" +
                    variable_name +
                    r" = " +
                    sp.latex(answer) +
                    r"+C"
                )

            elif operation == "Expansion":

                answer = sp.expand(expr)

                st.markdown("### Step 3: Expansion")

                st.latex(sp.latex(answer))

            elif operation == "Factorization":

                answer = sp.factor(expr)

                st.markdown("### Step 3: Factorization")

                st.latex(sp.latex(answer))

            elif operation == "Trigonometry":

                answer = sp.trigsimp(expr)

                st.markdown("### Step 3: Trigonometric Simplification")

                st.latex(sp.latex(answer))

            st.markdown("### Final Answer")

            st.markdown(
                f'<div class="result"><h3>Result</h3></div>',
                unsafe_allow_html=True
            )

            st.latex(sp.latex(answer))

            st.success("Calculation completed successfully.")

    except Exception as e:

        st.error(
            "Unable to solve this expression. "
            "Check your mathematical syntax."
        )

        st.caption(str(e))

st.divider()

st.header("📚 Mathematical Formula Library")

with st.expander("Algebra"):

    st.latex(r"(a+b)^2=a^2+2ab+b^2")

    st.latex(r"a^2-b^2=(a-b)(a+b)")

with st.expander("Differentiation"):

    st.latex(r"\frac{d}{dx}(x^n)=nx^{n-1}")

    st.latex(r"\frac{d}{dx}(\sin x)=\cos x")

with st.expander("Integration"):

    st.latex(r"\int x^n dx=\frac{x^{n+1}}{n+1}+C")

    st.latex(r"\int \cos x\,dx=\sin x+C")

st.caption("ORBITMATRIX AI | MATHEMATICAL CALCULATION ENGINE")

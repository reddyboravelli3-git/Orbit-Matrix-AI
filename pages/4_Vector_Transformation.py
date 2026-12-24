
import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(
    page_title="Vector Transformation | OrbitMatrix AI",
    page_icon="🔄",
    layout="wide"
)

st.markdown("""
<style>
.stApp {background:#071426;color:#EAF4FF;}
h1,h2,h3 {color:#55BFFF !important;}
</style>
""", unsafe_allow_html=True)

st.title("🔄 Vector Transformation")
st.write("Transform vectors using linear algebra and geometric operations.")

dimension = st.radio(
    "Select Dimension",
    ["2D", "3D"],
    horizontal=True
)

st.divider()

if dimension == "2D":
    n = 2
else:
    n = 3

st.subheader("Input Vector")

cols = st.columns(n)

vector = []

for i in range(n):

    with cols[i]:

        vector.append(
            st.number_input(
                f"{['X','Y','Z'][i]} Coordinate",
                value=float(1 if i == 0 else 0),
                key=f"vector_{n}_{i}"
            )
        )

v = np.array(vector, dtype=float)

st.divider()

operation = st.selectbox(
    "Transformation Type",
    ["Rotation", "Scaling", "Translation"]
)

if operation == "Rotation":

    st.subheader("Rotation Angles")

    c1, c2, c3 = st.columns(3)

    with c1:
        angle_x = st.slider("X Rotation", 0, 360, 0)

    with c2:
        angle_y = st.slider("Y Rotation", 0, 360, 0)

    with c3:
        angle_z = st.slider("Z Rotation", 0, 360, 45)

    def Rx(a):
        a = np.radians(a)
        return np.array([
            [1, 0, 0],
            [0, np.cos(a), -np.sin(a)],
            [0, np.sin(a), np.cos(a)]
        ])

    def Ry(a):
        a = np.radians(a)
        return np.array([
            [np.cos(a), 0, np.sin(a)],
            [0, 1, 0],
            [-np.sin(a), 0, np.cos(a)]
        ])

    def Rz(a):
        a = np.radians(a)
        return np.array([
            [np.cos(a), -np.sin(a), 0],
            [np.sin(a), np.cos(a), 0],
            [0, 0, 1]
        ])

    if n == 3:

        T = Rz(angle_z) @ Ry(angle_y) @ Rx(angle_x)

    else:

        a = np.radians(angle_z)

        T = np.array([
            [np.cos(a), -np.sin(a)],
            [np.sin(a), np.cos(a)]
        ])

    result = T @ v

elif operation == "Scaling":

    scales = []

    cols = st.columns(n)

    for i in range(n):

        with cols[i]:

            scales.append(
                st.number_input(
                    f"Scale {['X','Y','Z'][i]}",
                    value=2.0,
                    key=f"scale_{n}_{i}"
                )
            )

    T = np.diag(scales)

    result = T @ v

else:

    translations = []

    cols = st.columns(n)

    for i in range(n):

        with cols[i]:

            translations.append(
                st.number_input(
                    f"Translation {['X','Y','Z'][i]}",
                    value=1.0,
                    key=f"translation_{n}_{i}"
                )
            )

    result = v + np.array(translations)

st.divider()

st.header("Transformation Results")

c1, c2 = st.columns(2)

with c1:

    st.subheader("Original Vector")

    st.code(str(v))

with c2:

    st.subheader("Transformed Vector")

    st.code(np.array2string(result, precision=4))

st.divider()

st.header("📊 Vector Visualization")

if n == 2:

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=[0, v[0]],
        y=[0, v[1]],
        mode="lines+markers",
        name="Original Vector",
        line=dict(color="#54BFFF", width=5)
    ))

    fig.add_trace(go.Scatter(
        x=[0, result[0]],
        y=[0, result[1]],
        mode="lines+markers",
        name="Transformed Vector",
        line=dict(color="#00E6A8", width=5)
    ))

    fig.update_layout(
        template="plotly_dark",
        height=500,
        title="2D Vector Transformation",
        xaxis_title="X Axis",
        yaxis_title="Y Axis",
        paper_bgcolor="#071426",
        plot_bgcolor="#0B1C32"
    )

else:

    fig = go.Figure()

    fig.add_trace(go.Scatter3d(
        x=[0, v[0]],
        y=[0, v[1]],
        z=[0, v[2]],
        mode="lines+markers",
        name="Original Vector",
        line=dict(color="#54BFFF", width=8)
    ))

    fig.add_trace(go.Scatter3d(
        x=[0, result[0]],
        y=[0, result[1]],
        z=[0, result[2]],
        mode="lines+markers",
        name="Transformed Vector",
        line=dict(color="#00E6A8", width=8)
    ))

    fig.update_layout(
        template="plotly_dark",
        height=600,
        title="3D Vector Transformation",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="cube"
        ),
        paper_bgcolor="#071426"
    )

st.plotly_chart(fig, use_container_width=True)

st.success("Vector transformation completed successfully.")

st.caption("ORBITMATRIX AI | VECTOR TRANSFORMATION")

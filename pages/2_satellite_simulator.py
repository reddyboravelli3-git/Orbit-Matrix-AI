
import streamlit as st
import streamlit.components.v1 as components
import numpy as np

# ==========================================================
# ORBITMATRIX AI - ADVANCED 3D SATELLITE SIMULATOR
# ==========================================================

st.set_page_config(
    page_title="OrbitMatrix AI | Satellite Simulator",
    page_icon="🛰️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #050D1B;
    color: #EAF4FF;
}
h1, h2, h3 {
    color: #56BCFF !important;
}
[data-testid="stSidebar"] {
    background: #0B1729;
}
</style>
""", unsafe_allow_html=True)

st.title("🛰️ ORBITMATRIX AI")
st.subheader("Advanced Three.js Satellite Simulation")

st.write(
    "Explore the mathematics of satellite orientation, "
    "three-dimensional transformations and orbital motion."
)

st.divider()

# ==========================================================
# PYTHON ROTATION MATRICES
# ==========================================================

def rotation_x(angle):
    a = np.radians(angle)
    return np.array([
        [1, 0, 0],
        [0, np.cos(a), -np.sin(a)],
        [0, np.sin(a), np.cos(a)]
    ])

def rotation_y(angle):
    a = np.radians(angle)
    return np.array([
        [np.cos(a), 0, np.sin(a)],
        [0, 1, 0],
        [-np.sin(a), 0, np.cos(a)]
    ])

def rotation_z(angle):
    a = np.radians(angle)
    return np.array([
        [np.cos(a), -np.sin(a), 0],
        [np.sin(a), np.cos(a), 0],
        [0, 0, 1]
    ])

# ==========================================================
# MISSION CONTROL
# ==========================================================

st.header("🎮 Satellite Mission Control")

c1, c2, c3 = st.columns(3)

with c1:
    x_angle = st.slider("X Rotation", 0, 360, 20)

with c2:
    y_angle = st.slider("Y Rotation", 0, 360, 15)

with c3:
    z_angle = st.slider("Z Rotation", 0, 360, 30)

c4, c5 = st.columns(2)

with c4:
    orbit_angle = st.slider(
        "Orbital Position",
        0, 360, 35
    )

with c5:
    animate_orbit = st.toggle(
        "Enable Orbital Animation",
        value=True
    )

# ==========================================================
# MATRIX CALCULATION
# ==========================================================

Rx = rotation_x(x_angle)
Ry = rotation_y(y_angle)
Rz = rotation_z(z_angle)

R = Rz @ Ry @ Rx

determinant = np.linalg.det(R)

orthogonality_error = np.linalg.norm(
    R.T @ R - np.eye(3)
)

# ==========================================================
# THREE.JS SIMULATION
# ==========================================================

html = r"""
<!DOCTYPE html>
<html>
<head>

<meta charset="UTF-8">

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    overflow: hidden;
    background: #020817;
    font-family: Arial, sans-serif;
}

#space {
    width: 100%;
    height: 760px;
    position: relative;
    overflow: hidden;
    border-radius: 14px;
    background: #020817;
}

canvas {
    display: block;
}

#hud {
    position: absolute;
    top: 16px;
    left: 16px;
    z-index: 5;
    padding: 15px;
    border: 1px solid rgba(75,180,255,.4);
    border-radius: 10px;
    background: rgba(4,16,35,.8);
    color: white;
    pointer-events: none;
}

#hud strong {
    color: #55c5ff;
    font-size: 14px;
    letter-spacing: 1px;
}

#hud small {
    display: block;
    margin-top: 8px;
    font-size: 11px;
    color: #c4e6ff;
}

#status {
    position: absolute;
    bottom: 15px;
    left: 16px;
    color: #76ceff;
    font-size: 11px;
    z-index: 5;
    pointer-events: none;
}

#loading {
    position: absolute;
    inset: 0;
    z-index: 10;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #061226;
    color: #72caff;
}

</style>

<script type="importmap">
{
    "imports": {
        "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
        "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"
    }
}
</script>

</head>

<body>

<div id="space">

    <div id="loading">
        INITIALIZING ORBITMATRIX AI...
    </div>

    <div id="hud">
        <strong>ORBITMATRIX AI | MISSION CONTROL</strong>
        <small>SPACECRAFT: OM-01</small>
        <small id="earthStatus">EARTH: LOADING</small>
        <small id="orbitStatus">ORBIT: INITIALIZING</small>
        <small>ENGINE: THREE.JS</small>
    </div>

    <div id="status">
        3D SIMULATION | EARTH | SATELLITE | ORBITAL MECHANICS
    </div>

</div>

<script type="module">

import * as THREE from 'three';

import {
    OrbitControls
} from 'three/addons/controls/OrbitControls.js';

// ========================================================
// SCENE AND CAMERA
// ========================================================

const container = document.getElementById('space');

const scene = new THREE.Scene();

scene.background = new THREE.Color(0x020817);

const camera = new THREE.PerspectiveCamera(
    42,
    container.clientWidth / container.clientHeight,
    0.1,
    1000
);

camera.position.set(7, 4.5, 8);

const renderer = new THREE.WebGLRenderer({
    antialias: true,
    alpha: false
});

renderer.setSize(
    container.clientWidth,
    container.clientHeight
);

renderer.setPixelRatio(
    Math.min(window.devicePixelRatio, 2)
);

renderer.outputColorSpace = THREE.SRGBColorSpace;

renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.25;

renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

container.appendChild(renderer.domElement);

// ========================================================
// CAMERA CONTROLS
// ========================================================

const controls = new OrbitControls(
    camera,
    renderer.domElement
);

controls.enableDamping = true;
controls.dampingFactor = 0.05;

controls.minDistance = 2.7;
controls.maxDistance = 16;

controls.target.set(0, 0, 0);

// ========================================================
// REALISTIC SPACE LIGHTING
// ========================================================

// Natural ambient illumination
scene.add(
    new THREE.AmbientLight(
        0xffffff,
        1.15
    )
);

// Main sunlight
const sun = new THREE.DirectionalLight(
    0xffffff,
    2.6
);

sun.position.set(7, 4, 7);

sun.castShadow = true;

scene.add(sun);

// Blue fill illumination
const fillLight = new THREE.DirectionalLight(
    0x9acbff,
    1.0
);

fillLight.position.set(-6, 3, 5);

scene.add(fillLight);

// Soft environmental lighting
const hemisphere = new THREE.HemisphereLight(
    0xc7e5ff,
    0x26344b,
    0.8
);

scene.add(hemisphere);

// ========================================================
// STAR FIELD
// ========================================================

const starPositions = [];

for (let i = 0; i < 4500; i++) {

    const radius = 40 + Math.random() * 60;

    const theta = Math.random() * Math.PI * 2;

    const phi = Math.acos(
        2 * Math.random() - 1
    );

    starPositions.push(
        radius * Math.sin(phi) * Math.cos(theta),
        radius * Math.cos(phi),
        radius * Math.sin(phi) * Math.sin(theta)
    );
}

const starGeometry = new THREE.BufferGeometry();

starGeometry.setAttribute(
    'position',
    new THREE.Float32BufferAttribute(
        starPositions, 3
    )
);

const stars = new THREE.Points(
    starGeometry,
    new THREE.PointsMaterial({
        color: 0xffffff,
        size: 0.065,
        transparent: true,
        opacity: 0.9
    })
);

scene.add(stars);

// ========================================================
// EARTH GROUP
// ========================================================

const earthGroup = new THREE.Group();

scene.add(earthGroup);

// ========================================================
// EARTH SPHERE
// ========================================================

const earthGeometry = new THREE.SphereGeometry(
    1.65,
    256,
    256
);

const earthMaterial = new THREE.MeshPhongMaterial({

    color: 0xffffff,

    shininess: 12,

    specular: new THREE.Color(0x223344)

});

const earth = new THREE.Mesh(
    earthGeometry,
    earthMaterial
);

earth.castShadow = true;
earth.receiveShadow = true;

earthGroup.add(earth);

// ========================================================
// PHOTOGRAPHIC EARTH TEXTURE
// ========================================================

// Colorful Earth map
const earthURL =
'https://assets.science.nasa.gov/content/dam/science/esd/eo/images/bmng/bmng-base/july/world.200407.3x5400x2700.jpg';

// Cloud map
const cloudURL =
'https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/textures/planets/earth_clouds_1024.png';

const loader = new THREE.TextureLoader();

loader.setCrossOrigin('anonymous');

// Load Earth color map
loader.load(

    earthURL,

    function(texture) {

        texture.colorSpace = THREE.SRGBColorSpace;

        texture.anisotropy =
            renderer.capabilities.getMaxAnisotropy();

        texture.minFilter =
            THREE.LinearMipmapLinearFilter;

        texture.magFilter =
            THREE.LinearFilter;

        earth.material.map = texture;

        earth.material.color.set(0xffffff);

        earth.material.needsUpdate = true;

        document.getElementById(
            'earthStatus'
        ).textContent = 'EARTH: PHOTOGRAPHIC TEXTURE LOADED';

    },

    undefined,

    function(error) {

        console.error(error);

        document.getElementById(
            'earthStatus'
        ).textContent = 'EARTH: TEXTURE LOAD FAILED';

    }

);

// ========================================================
// CLOUD LAYER
// ========================================================

const cloudGeometry = new THREE.SphereGeometry(
    1.674,
    192,
    192
);

const cloudMaterial = new THREE.MeshPhongMaterial({

    color: 0xffffff,

    transparent: true,

    opacity: 0.42,

    depthWrite: false,

    shininess: 5

});

const clouds = new THREE.Mesh(
    cloudGeometry,
    cloudMaterial
);

earthGroup.add(clouds);

loader.load(

    cloudURL,

    function(texture) {

        texture.colorSpace = THREE.SRGBColorSpace;

        texture.anisotropy =
            renderer.capabilities.getMaxAnisotropy();

        clouds.material.map = texture;

        clouds.material.needsUpdate = true;

    },

    undefined,

    function(error) {

        console.warn('Cloud texture unavailable', error);

    }

);

// ========================================================
// BLUE ATMOSPHERE
// ========================================================

const atmosphere = new THREE.Mesh(

    new THREE.SphereGeometry(
        1.72,
        160,
        160
    ),

    new THREE.MeshBasicMaterial({

        color: 0x329dff,

        transparent: true,

        opacity: 0.09,

        side: THREE.BackSide,

        blending: THREE.AdditiveBlending,

        depthWrite: false

    })

);

earthGroup.add(atmosphere);

// Outer atmospheric glow
const outerGlow = new THREE.Mesh(

    new THREE.SphereGeometry(
        1.77,
        128,
        128
    ),

    new THREE.MeshBasicMaterial({

        color: 0x176dca,

        transparent: true,

        opacity: 0.035,

        side: THREE.BackSide,

        blending: THREE.AdditiveBlending,

        depthWrite: false

    })

);

earthGroup.add(outerGlow);

// ========================================================
// ORBITAL TRAJECTORY
// ========================================================

const orbitRadius = 3.15;

const inclination = THREE.MathUtils.degToRad(28);

const orbitPoints = [];

for (let i = 0; i <= 600; i++) {

    const t = i / 600 * Math.PI * 2;

    orbitPoints.push(

        new THREE.Vector3(

            orbitRadius * Math.cos(t),

            orbitRadius * Math.sin(t) *
                Math.sin(inclination),

            orbitRadius * Math.sin(t) *
                Math.cos(inclination)

        )

    );

}

const orbitGeometry = new THREE.BufferGeometry()
    .setFromPoints(orbitPoints);

const orbitMaterial = new THREE.LineDashedMaterial({

    color: 0x35baff,

    dashSize: 0.12,

    gapSize: 0.07,

    transparent: true,

    opacity: 0.8

});

const orbitLine = new THREE.Line(
    orbitGeometry,
    orbitMaterial
);

orbitLine.computeLineDistances();

scene.add(orbitLine);

// ========================================================
// SATELLITE BODY
// ========================================================

const satellite = new THREE.Group();

scene.add(satellite);

const bodyMaterial = new THREE.MeshStandardMaterial({

    color: 0xb7c5d4,

    metalness: 0.8,

    roughness: 0.3

});

const goldMaterial = new THREE.MeshStandardMaterial({

    color: 0xc89b43,

    metalness: 0.8,

    roughness: 0.35

});

const body = new THREE.Mesh(

    new THREE.BoxGeometry(
        0.72, 0.65, 0.72
    ),

    bodyMaterial

);

body.castShadow = true;

satellite.add(body);

// Metallic structural frame
const frame = new THREE.Mesh(

    new THREE.BoxGeometry(
        0.75, 0.68, 0.75
    ),

    new THREE.MeshStandardMaterial({

        color: 0xb58a3d,

        metalness: 0.85,

        roughness: 0.4,

        wireframe: true

    })

);

satellite.add(frame);

// Front instrument panel
const frontPanel = new THREE.Mesh(

    new THREE.BoxGeometry(
        0.42, 0.42, 0.025
    ),

    new THREE.MeshStandardMaterial({

        color: 0x345d80,

        metalness: 0.8,

        roughness: 0.3

    })

);

frontPanel.position.z = 0.38;

satellite.add(frontPanel);

// Instrument details
for (let i = 0; i < 4; i++) {

    const instrument = new THREE.Mesh(

        new THREE.BoxGeometry(
            0.12, 0.12, 0.07
        ),

        goldMaterial

    );

    instrument.position.set(

        i < 2 ? -0.24 : 0.24,

        i % 2 ? 0.24 : -0.24,

        0.42

    );

    satellite.add(instrument);

}

// ========================================================
// SOLAR PANELS
// ========================================================

function createSolarPanel(side) {

    const wing = new THREE.Group();

    wing.position.x = side * 0.43;

    const frame = new THREE.Mesh(

        new THREE.BoxGeometry(
            1.55, 1.0, 0.045
        ),

        new THREE.MeshStandardMaterial({

            color: 0x183d64,

            metalness: 0.8,

            roughness: 0.3

        })

    );

    wing.add(frame);

    const cellMaterial = new THREE.MeshStandardMaterial({

        color: 0x0864b5,

        metalness: 0.4,

        roughness: 0.25,

        emissive: 0x061b38

    });

    for (let row = 0; row < 4; row++) {

        for (let col = 0; col < 6; col++) {

            const cell = new THREE.Mesh(

                new THREE.BoxGeometry(
                    0.235, 0.215, 0.014
                ),

                cellMaterial

            );

            cell.position.set(

                -0.635 + col * 0.254,

                -0.365 + row * 0.245,

                0.032

            );

            wing.add(cell);

        }

    }

    const borderPoints = [

        [-0.775, -0.5, 0.05],
        [0.775, -0.5, 0.05],
        [0.775, 0.5, 0.05],
        [-0.775, 0.5, 0.05],
        [-0.775, -0.5, 0.05]

    ].map(p => new THREE.Vector3(...p));

    const border = new THREE.Line(

        new THREE.BufferGeometry()
            .setFromPoints(borderPoints),

        new THREE.LineBasicMaterial({
            color: 0x82d6ff
        })

    );

    wing.add(border);

    satellite.add(wing);

    const support = new THREE.Mesh(

        new THREE.CylinderGeometry(
            0.035, 0.035, 0.85, 16
        ),

        goldMaterial

    );

    support.rotation.z = Math.PI / 2;

    support.position.x = side * 0.82;

    satellite.add(support);

}

createSolarPanel(-1);

createSolarPanel(1);

// ========================================================
// COMMUNICATION ANTENNAS
// ========================================================

function addRod(start, end, radius, material) {

    const a = new THREE.Vector3(...start);

    const b = new THREE.Vector3(...end);

    const direction = new THREE.Vector3()
        .subVectors(b, a);

    const rod = new THREE.Mesh(

        new THREE.CylinderGeometry(
            radius,
            radius,
            direction.length(),
            12
        ),

        material

    );

    rod.position.copy(a).add(b).multiplyScalar(0.5);

    rod.quaternion.setFromUnitVectors(

        new THREE.Vector3(0, 1, 0),

        direction.normalize()

    );

    satellite.add(rod);

}

const antennaMaterial = new THREE.MeshStandardMaterial({

    color: 0xe2eaf1,

    metalness: 0.9,

    roughness: 0.2

});

addRod(
    [0, 0.3, 0],
    [0, 1.05, 0],
    0.025,
    antennaMaterial
);

addRod(
    [-0.2, 0.05, 0],
    [-0.75, 0.48, 0],
    0.018,
    antennaMaterial
);

addRod(
    [0.2, 0.05, 0],
    [0.75, 0.48, 0],
    0.018,
    antennaMaterial
);

// ========================================================
// PARABOLIC COMMUNICATION DISH
// ========================================================

const dishGeometry = new THREE.BufferGeometry();

const vertices = [];

const indices = [];

const radial = 24;

const angular = 48;

for (let i = 0; i <= radial; i++) {

    const radius = i / radial * 0.29;

    for (let j = 0; j <= angular; j++) {

        const angle = j / angular * Math.PI * 2;

        const x = radius * Math.cos(angle);

        const y = radius * Math.sin(angle);

        const z = -0.7 * radius * radius;

        vertices.push(x, y, z);

    }

}

for (let i = 0; i < radial; i++) {

    for (let j = 0; j < angular; j++) {

        const a = i * (angular + 1) + j;

        const b = a + angular + 1;

        indices.push(a, b, a + 1);

        indices.push(b, b + 1, a + 1);

    }

}

dishGeometry.setAttribute(
    'position',
    new THREE.Float32BufferAttribute(vertices, 3)
);

dishGeometry.setIndex(indices);

dishGeometry.computeVertexNormals();

const dish = new THREE.Mesh(

    dishGeometry,

    new THREE.MeshStandardMaterial({

        color: 0xe0e9f1,

        metalness: 0.8,

        roughness: 0.25,

        side: THREE.DoubleSide

    })

);

dish.position.set(0.15, -0.36, 0.45);

satellite.add(dish);

// ========================================================
// NAVIGATION LIGHT
// ========================================================

const navLight = new THREE.Mesh(

    new THREE.SphereGeometry(
        0.045, 16, 16
    ),

    new THREE.MeshBasicMaterial({
        color: 0xff3030
    })

);

navLight.position.set(0.35, 0.32, 0.37);

satellite.add(navLight);

// ========================================================
// ROTATION MATRICES
// ========================================================

const rx = new THREE.Matrix4().makeRotationX(
    THREE.MathUtils.degToRad(__X__)
);

const ry = new THREE.Matrix4().makeRotationY(
    THREE.MathUtils.degToRad(__Y__)
);

const rz = new THREE.Matrix4().makeRotationZ(
    THREE.MathUtils.degToRad(__Z__)
);

// R = Rz × Ry × Rx
const rotationMatrix = new THREE.Matrix4()
    .multiplyMatrices(rz, ry)
    .multiply(rx);

satellite.quaternion.setFromRotationMatrix(
    rotationMatrix
);

// ========================================================
// ORBITAL ANIMATION
// ========================================================

let orbitAngle =
    THREE.MathUtils.degToRad(__ORBIT__);

const autoOrbit = __ANIMATE__;

const orbitStatus =
    document.getElementById('orbitStatus');

function updateOrbit() {

    satellite.position.set(

        orbitRadius * Math.cos(orbitAngle),

        orbitRadius * Math.sin(orbitAngle) *
            Math.sin(inclination),

        orbitRadius * Math.sin(orbitAngle) *
            Math.cos(inclination)

    );

    orbitStatus.textContent =
        'ORBIT POSITION: ' +
        THREE.MathUtils.radToDeg(orbitAngle).toFixed(1) +
        '°';

}

updateOrbit();

// ========================================================
// ANIMATION LOOP
// ========================================================

const clock = new THREE.Clock();

function animate() {

    requestAnimationFrame(animate);

    const delta = Math.min(
        clock.getDelta(), 0.05
    );

    if (autoOrbit) {

        orbitAngle += delta * 0.18;

        updateOrbit();

    }

    // Earth rotation
    earth.rotation.y += delta * 0.025;

    // Independent cloud rotation
    clouds.rotation.y += delta * 0.032;

    controls.update();

    renderer.render(scene, camera);

}

animate();

// ========================================================
// RESPONSIVE RENDERING
// ========================================================

const resizeObserver = new ResizeObserver(() => {

    const width = container.clientWidth;

    const height = container.clientHeight;

    camera.aspect = width / height;

    camera.updateProjectionMatrix();

    renderer.setSize(width, height);

});

resizeObserver.observe(container);

// ========================================================
// FINISH LOADING
// ========================================================

document.getElementById('loading').style.display = 'none';

</script>

</body>
</html>
"""

# ==========================================================
# INSERT STREAMLIT VALUES
# ==========================================================

html = html.replace("__X__", str(x_angle))
html = html.replace("__Y__", str(y_angle))
html = html.replace("__Z__", str(z_angle))

html = html.replace(
    "__ORBIT__",
    str(orbit_angle)
)

html = html.replace(
    "__ANIMATE__",
    "true" if animate_orbit else "false"
)

# ==========================================================
# DISPLAY SIMULATION
# ==========================================================

st.divider()

st.header("🌍 Real-Time 3D Earth and Satellite")

components.html(
    html,
    height=775,
    scrolling=False
)

st.caption(
    "Drag to rotate the camera | Scroll to zoom | "
    "Use Mission Control to change satellite orientation."
)

# ==========================================================
# MATHEMATICAL DASHBOARD
# ==========================================================

st.divider()

st.header("📐 Mathematical Analysis")

left, right = st.columns([1.3, 1])

with left:

    st.subheader("Combined Rotation Matrix")

    st.code(
        np.array2string(
            R,
            precision=4,
            suppress_small=True
        ),
        language="text"
    )

with right:

    st.subheader("Matrix Properties")

    st.metric(
        "Determinant",
        f"{determinant:.6f}"
    )

    st.metric(
        "Orthogonality Error",
        f"{orthogonality_error:.8f}"
    )

    st.metric(
        "Rotation Order",
        "Rz × Ry × Rx"
    )

# ==========================================================
# MATHEMATICAL EXPLANATION
# ==========================================================

st.divider()

st.header("🧮 Mathematics Behind Satellite Orientation")

with st.expander("Explore the rotation matrices"):

    st.markdown(r"""
    ### 1. X-axis rotation

    \[
    R_x =
    \begin{bmatrix}
    1&0&0\\
    0&\cos\theta&-\sin\theta\\
    0&\sin\theta&\cos\theta
    \end{bmatrix}
    \]

    ### 2. Y-axis rotation

    \[
    R_y =
    \begin{bmatrix}
    \cos\theta&0&\sin\theta\\
    0&1&0\\
    -\sin\theta&0&\cos\theta
    \end{bmatrix}
    \]

    ### 3. Z-axis rotation

    \[
    R_z =
    \begin{bmatrix}
    \cos\theta&-\sin\theta&0\\
    \sin\theta&\cos\theta&0\\
    0&0&1
    \end{bmatrix}
    \]

    ### 4. Combined rotation

    \[
    R=R_zR_yR_x
    \]

    ### 5. Important properties

    - Determinant = 1
    - Transpose = Inverse
    - Vector lengths are preserved.
    - Angles between vectors are preserved.
    """)

st.success(
    "OrbitMatrix AI simulation initialized successfully!"
)

st.caption(
    "ORBITMATRIX AI | Where Mathematics Meets Space Technology"
)

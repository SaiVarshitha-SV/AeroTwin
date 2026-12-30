
import { useEffect, useMemo, useState } from "react";
import { Canvas } from "@react-three/fiber";
import { OrbitControls, Grid } from "@react-three/drei";
import * as THREE from "three";
import "./App.css";

function Blade({ points }) {
  const geometry = useMemo(() => {
    const shape = new THREE.Shape();

    points.forEach((point, index) => {
      if (index === 0) {
        shape.moveTo(point.x, point.y);
      } else {
        shape.lineTo(point.x, point.y);
      }
    });

    const bladeGeometry = new THREE.ExtrudeGeometry(shape, {
      depth: 0.5,
      bevelEnabled: false,
      curveSegments: 1
    });

    bladeGeometry.center();
    bladeGeometry.computeVertexNormals();

    return bladeGeometry;
  }, [points]);

  return (
    <mesh geometry={geometry}>
      <meshStandardMaterial
        color="#4682b4"
        metalness={0.35}
        roughness={0.45}
        side={THREE.DoubleSide}
      />
    </mesh>
  );
}

function App() {
  const [points, setPoints] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("/data/ls94_blade_profile.json")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Could not load blade geometry.");
        }
        return response.json();
      })
      .then((data) => {
        setPoints(data.points);
      })
      .catch((err) => setError(err.message));
  }, []);

  return (
    <main className="app">
      <header>
        <h1>AeroTwin</h1>
        <p>LS-94 Turbine Blade Geometry Visualization</p>
      </header>

      <section className="viewer">
        {error && <p className="error">{error}</p>}

        {points.length > 0 ? (
          <Canvas camera={{ position: [0, 0, 15], fov: 45 }}>
            <ambientLight intensity={1.2} />
            <directionalLight position={[5, 8, 10]} intensity={2} />

            <Blade points={points} />

            <Grid
              args={[20, 20]}
              position={[0, 0, -0.4]}
              cellSize={1}
              sectionSize={5}
              fadeDistance={30}
            />

            <OrbitControls makeDefault />
          </Canvas>
        ) : (
          !error && <p className="loading">Loading LS-94 geometry...</p>
        )}
      </section>

      <footer>
        <p>Source: LS-94 experimental geometry workbook</p>
        <p>Profile points: {points.length}</p>
        <p>Visualization: Extruded 2D profile (illustrative depth)</p>
      </footer>
    </main>
  );
}

export default App;

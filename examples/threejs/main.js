import * as THREE from "three";

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x080d18);
const camera = new THREE.PerspectiveCamera(55, innerWidth / innerHeight, 0.1, 100);
camera.position.set(0, 1.5, 8);

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(innerWidth, innerHeight);
document.body.appendChild(renderer.domElement);

scene.add(new THREE.AmbientLight(0xffffff, 1.1));
const key = new THREE.PointLight(0x65aaff, 35, 30);
key.position.set(2, 3, 4);
scene.add(key);

const count = 1800;
const positions = new Float32Array(count * 3);
const colors = new Float32Array(count * 3);
for (let i = 0; i < count; i++) {
  const radius = 1.2 + Math.random() * 3.2;
  const angle = Math.random() * Math.PI * 2;
  positions[i * 3] = Math.cos(angle) * radius;
  positions[i * 3 + 1] = (Math.random() - 0.5) * 3.5;
  positions[i * 3 + 2] = Math.sin(angle) * radius;
  const tint = 0.55 + Math.random() * 0.45;
  colors.set([0.25 * tint, 0.55 * tint, tint], i * 3);
}
const geometry = new THREE.BufferGeometry();
geometry.setAttribute("position", new THREE.BufferAttribute(positions, 3));
geometry.setAttribute("color", new THREE.BufferAttribute(colors, 3));
const points = new THREE.Points(
  geometry,
  new THREE.PointsMaterial({ size: 0.035, vertexColors: true, transparent: true, opacity: 0.9 })
);
scene.add(points);

const clock = new THREE.Clock();
function animate() {
  requestAnimationFrame(animate);
  const t = clock.getElapsedTime();
  points.rotation.y = t * 0.08;
  points.rotation.x = Math.sin(t * 0.15) * 0.08;
  renderer.render(scene, camera);
}
animate();

addEventListener("resize", () => {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});

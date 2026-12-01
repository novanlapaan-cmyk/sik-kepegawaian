import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
import { getAuth, signInWithEmailAndPassword, onAuthStateChanged, signOut } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
import { getFirestore, collection, onSnapshot, doc, setDoc, deleteDoc, writeBatch } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js";
import { firebaseConfig } from "./firebase-config.js";
import { SEED } from "./seed-data.js";

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const db = getFirestore(app);
const COL = "pegawai";
const $ = (id) => document.getElementById(id);
const DEPT_COLORS = ["--d1", "--d2", "--d3", "--d4", "--d5", "--d6"];
let data = [], unsub = null, editing = false;

const rp = (n) => "Rp " + Number(n || 0).toLocaleString("id-ID");
const tgl = (s) => s ? new Date(s + "T00:00:00").toLocaleDateString("id-ID", { day: "numeric", month: "short", year: "numeric" }) : "-";
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const toast = (msg) => { const t = $("toast"); t.textContent = msg; t.classList.add("show"); setTimeout(() => t.classList.remove("show"), 2200); };

// ---------- Auth ----------
$("login-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  $("login-error").textContent = "";
  try {
    await signInWithEmailAndPassword(auth, $("login-email").value, $("login-pass").value);
  } catch {
    $("login-error").textContent = "Email atau kata sandi salah. Periksa lagi lalu coba masuk.";
  }
});
$("btn-logout").addEventListener("click", () => signOut(auth));

onAuthStateChanged(auth, (user) => {
  $("login-view").hidden = !!user;
  $("app-view").hidden = !user;
  if (user) {
    $("user-email").textContent = user.email;
    unsub = onSnapshot(collection(db, COL), (snap) => {
      data = snap.docs.map((d) => d.data()).sort((a, b) => a.nama.localeCompare(b.nama, "id"));
      render();
    }, () => toast("Gagal memuat data. Periksa aturan Firestore."));
  } else if (unsub) { unsub(); unsub = null; data = []; }
});

// ---------- Render ----------
const deptList = () => [...new Set(data.map((p) => p.departemen))].sort();
const deptColor = (d) => `var(${DEPT_COLORS[Math.max(0, deptList().indexOf(d)) % DEPT_COLORS.length]})`;

function filtered() {
  const q = $("q").value.trim().toLowerCase(), fd = $("f-dept").value, fs = $("f-status").value;
  return data.filter((p) =>
    (!fd || p.departemen === fd) && (!fs || p.status === fs) &&
    (!q || [p.nama, p.nip, p.jabatan].some((v) => String(v).toLowerCase().includes(q))));
}

function render() {
  const depts = deptList();
  const cur = $("f-dept").value;
  $("f-dept").innerHTML = '<option value="">Semua

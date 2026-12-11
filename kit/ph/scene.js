// GROWTH cartoon: parents home -> slow perfect scales (😇, Mum watching in the doorway); Mum leaves, door shuts -> Zoe cracks knuckles, Mountain King gets EPIC (😈); door opens, Mum forgot her keys -> Zoe snaps back to scales.
import { THREE, T, B, DUR, $, clamp, lerp, ease, easeIO, back, pop, win, v3, scene, camera, M, box, add, label, emoji, sc, person, pose, playArms, piano, keyFlash, playing, room, caption, chip, flash, look, start } from "../ck/ck.js";
const ORDER = ["home", "leave", "shut", "crack", "epic", "back", "snap", "ask"];
const beat = (t) => { let b = "home"; for (const k of ORDER) if (t >= B[k] - 0.01) b = k; return b; };
room(0, "#E6D8EE"); const pi = piano(-0.6, -1.2);
const zoe = add(person("#3CB8A3", "#C68A5E", "#1C1410", { long: true }), -0.6, 0.25, 0.4); zoe.rotation.y = Math.PI;
// door in the back wall, right side
add(box(1.5, 2.9, 0.25, "#5A3A28", 0.02), 1.7, 1.45, -3.82); const opening = add(box(1.2, 2.6, 0.05, "#2A1A12", 0), 1.7, 1.3, -3.7);
const hinge = add(new THREE.Group(), 1.1, 0, -3.62); const door = add(box(1.2, 2.6, 0.1, "#A0673E", 0.03), 0.6, 1.3, 0, hinge); add(box(0.1, 0.1, 0.12, "#F2C66B", 0.03), 1.0, 1.25, 0.06, hinge);
const mum = add(person("#8E5CC4", "#E0A47A", "#6B3A1C", { long: true }), 1.7, 0, -3.1); mum.rotation.y = -0.45;
const halo = add(emoji("😇", 0.8), -0.6, 3.15, 0.4), devil = add(emoji("😈", 0.9), -0.6, 3.15, 0.4), keys = add(emoji("🔑", 0.7), 2.15, 2.9, -2.8), fire = add(emoji("🔥", 0.8), 0.7, 2.6, 0.4);
const notes = Array.from({ length: 10 }, (_, i) => add(emoji(i % 2 ? "🎵" : "♪", 0.5), 0, -5, 0));
const crossed = add(emoji("💪", 0.6), 0, -5, 0);
start((t) => {
  const k = beat(t), polite = t < B.shut || t >= B.snap, epic = t >= B.epic && t < B.back;
  // Zoe
  const ev = T.keys; const on = playing(ev, t, polite ? 0.5 : 0.3);
  if (k === "crack") { const c = Math.sin((t - B.crack) * 22); pose(zoe, { aL: -1.9 + 0.3 * c, aR: -1.9 - 0.3 * c, aLz: 0.5, aRz: -0.5, head: -0.1 }); }
  else if (polite) { playArms(zoe, on, t, 5, 0.12); zoe.userData.head.rotation.set(-0.05, 0, 0); zoe.userData.body.rotation.set(0, 0, 0); }
  else if (epic) { const sp = 14 + (t - B.epic) * 4; playArms(zoe, true, t, sp, 0.5); zoe.userData.aL.rotation.z = 0.25 * Math.sin(t * sp * 0.5); zoe.userData.aR.rotation.z = -0.25 * Math.sin(t * sp * 0.5 + 1);
    zoe.userData.head.rotation.set(0.25 * Math.sin(t * sp * 0.5), 0.2 * Math.sin(t * 5), 0); zoe.userData.body.rotation.set(0, 0, 0.08 * Math.sin(t * sp * 0.25)); }
  else { pose(zoe, { aL: -1.1, aR: -1.1 }); }
  // snap back: a tiny freeze then stiff
  if (k === "back") { pose(zoe, { aL: -2.6, aR: -2.6, aLz: 0.3, aRz: -0.3, head: -0.3 }); zoe.userData.body.rotation.set(0, 0, 0); }
  zoe.position.y = 0.25 + (epic ? 0.06 * Math.abs(Math.sin(t * 12)) : 0);
  keyFlash(pi, ev, t, epic ? "#FF5A3A" : "#3CB8A3");
  // halo / devil
  halo.position.set(-0.6, 3.15 + 0.06 * Math.sin(t * 3), 0.4); sc(halo, polite && k !== "back" ? (t < 0.3 ? back(t / 0.3) : t >= B.snap ? back((t - B.snap) / 0.3) : 1) : 0);
  devil.position.set(-0.6, 3.2 + 0.08 * Math.sin(t * 8), 0.4); sc(devil, !polite && k !== "back" ? back((t - B.shut - 0.1) / 0.3) * (1 + 0.08 * Math.sin(t * 16)) : 0);
  sc(fire, epic && t > B.epic + 2.0 ? back((t - B.epic - 2.0) / 0.3) * (0.9 + 0.15 * Math.sin(t * 20)) : 0); fire.position.y = 2.6 + 0.1 * Math.sin(t * 9);
  sc(crossed, 0);
  notes.forEach((n, i) => { const per = 0.9, a = ((t - B.epic - i * 0.17) % per + per) % per, live = epic && t - B.epic - i * 0.17 > 0; n.position.set(-0.6 + (i % 2 ? 1 : -1) * (0.4 + a * 1.6), 2.0 + a * 2.2, 0.2); n.rotation.z = a * 3; sc(n, live ? 1 - a / per : 0); });
  // Mum + door
  const lv = clamp((t - B.leave) / 0.55), ret = clamp((t - B.back) / 0.25), out = lv * (1 - ret);
  mum.position.set(1.7, 0, lerp(-3.1, -4.6, out)); mum.rotation.y = lerp(-0.55, Math.PI, clamp(lv * 2)) * (1 - ret) + (ret > 0 ? -0.55 * ret : 0);
  pose(mum, k === "back" || k === "snap" || k === "ask" ? { aR: -2.6, aRz: -0.2, aL: -0.2, base: 0 } : { aL: -1.2, aR: -1.2, aLz: 0.7, aRz: -0.7, base: 0 });
  if (t < B.leave) mum.userData.head.rotation.set(0, 0.2 * Math.sin(t * 4), 0);
  const closed = t >= B.shut - 0.15 && t < B.back; const dk = t < B.back ? ease((t - (B.shut - 0.2)) / 0.2) : 1 - ease((t - B.back) / 0.22);
  hinge.rotation.y = lerp(-1.75, 0, dk);
  sc(keys, t >= B.back + 0.4 ? back((t - B.back - 0.4) / 0.3) : 0); keys.position.y = 2.95 + 0.06 * Math.sin(t * 6);
  // camera: calm wide -> push in + shake while epic -> wide again
  const ek = epic ? easeIO((t - B.epic) / (B.back - B.epic)) : 0;
  if (t < B.epic) look(v3(lerp(1.6, 1.3, t / B.epic), 3.2, lerp(9.6, 9.0, t / B.epic)), v3(0.45, 1.7, -1.5));
  else if (epic) look(v3(lerp(1.3, 0.4, ek), lerp(3.1, 2.8, ek), lerp(8.4, 4.8, ek)), v3(lerp(0.3, -0.5, ek), lerp(1.8, 2.0, ek), -1.0), 0.015 + 0.06 * ek, t);
  else look(v3(1.4, 3.2, 9.4), v3(0.45, 1.7, -1.5), k === "back" && t < B.back + 0.25 ? 0.08 : 0, t);
  // red/orange flicker while epic
  const tint = $("tint"); tint.style.background = "#FF7A3A"; tint.style.opacity = (epic ? (0.12 + 0.25 * ek) * (0.6 + 0.4 * Math.sin(t * 25)) : 0).toFixed(3);
  const CH = { home: "PARENTS <b>HOME</b> 😇", leave: "PARENTS <b>HOME</b> 😇", shut: "PARENTS <b class='hot'>GONE</b> 😈", crack: "PARENTS <b class='hot'>GONE</b> 😈", epic: "PARENTS <b class='hot'>GONE</b> 😈", back: "…THEY FORGOT <b class='gold'>THEIR KEYS</b> 🔑", snap: "…THEY FORGOT <b class='gold'>THEIR KEYS</b> 🔑", ask: "BE HONEST 👇" };
  const ct = { home: 0, leave: 0, shut: B.shut, crack: B.shut, epic: B.shut, back: B.back, snap: B.back, ask: B.ask }[k];
  chip(t, CH[k], ct); caption(t, 1330);
  const pill = $("pill"); if (!pill.dataset.h) { pill.innerHTML = "😇 or 😈? Comment 👇<small>Which grade are you? · betweenlessons.org</small>"; pill.dataset.h = 1; }
  const uk = ease((t - B.ask - 0.2) / 0.35); pill.style.opacity = uk; pill.style.transform = `translateX(-50%) translateY(${lerp(40, 0, uk).toFixed(1)}px)`;
  flash(t, [B.shut, B.back]);
});

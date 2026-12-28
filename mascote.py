"""Mascote 3D interativo em WebGL (Three.js) — Inspetor Caramelo (PC-SP) + Som Web Audio."""

from __future__ import annotations

from typing import Iterable


def render_som_alerta_html(tipo: str = "conclusao", nonce: int = 1) -> str:
    """Retorna HTML invisível com sintetizador Web Audio (100% offline) para tocar ao fim do timer."""
    if tipo == "pausa":
        notas = "[523.25, 659.25]"  # Dó5 -> Mi5 (suave: hora de voltar!)
    else:
        notas = "[523.25, 659.25, 783.99, 1046.5]"  # Fanfarra vitória Dó-Mi-Sol-Dó!

    return f"""<!DOCTYPE html>
<html><body style="margin:0;background:transparent;">
<script data-nonce="{nonce}">
(function() {{
  try {{
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    if (!AudioCtx) return;
    const ctx = new AudioCtx();
    const notes = {notas};
    notes.forEach((freq, idx) => {{
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "triangle";
      osc.frequency.value = freq;
      const start = ctx.currentTime + idx * 0.14;
      gain.gain.setValueAtTime(0.001, start);
      gain.gain.exponentialRampToValueAtTime(0.18, start + 0.03);
      gain.gain.exponentialRampToValueAtTime(0.001, start + 0.34);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(start);
      osc.stop(start + 0.36);
    }});
  }} catch (e) {{}}
}})();
</script>
</body></html>"""


def render_inspetor_caramelo_html(
    humor: str = "foco",
    tamanho: int = 176,
    acessorios: Iterable[str] | None = None,
) -> str:
    """Retorna documento HTML+Three.js autocontido renderizando o Inspetor Caramelo em 3D.

    Inclui iluminação PBR, animações 60fps, interação com o mouse, props por humor
    ('feliz', 'foco', 'alerta') e acessórios 3D desbloqueáveis da Lojinha:
    'oculos_taticos', 'caneca_cafe', 'colete_pcsp', 'aura_dourada'.
    """
    humor_valido = humor if humor in ("feliz", "foco", "alerta") else "foco"
    permitidos = {"oculos_taticos", "caneca_cafe", "colete_pcsp", "aura_dourada"}
    itens_ativos = sorted({str(x) for x in (acessorios or ()) if str(x) in permitidos})
    itens_csv = ",".join(itens_ativos)

    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  html, body {{
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    background: #0B0F19;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    user-select: none;
  }}
  #stage {{
    width: {tamanho}px;
    height: {tamanho}px;
    position: relative;
    border-radius: 20px;
    cursor: grab;
  }}
  #stage:active {{
    cursor: grabbing;
  }}
  canvas {{
    display: block;
    width: 100% !important;
    height: 100% !important;
  }}
  .fallback-badge {{
    display: none;
    width: 100%;
    height: 100%;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    color: #FACC15;
    font-family: sans-serif;
    font-weight: 700;
    font-size: 13px;
    text-align: center;
  }}
</style>
</head>
<body>
  <div id="stage" data-mood="{humor_valido}" data-items="{itens_csv}" title="Inspetor Caramelo 3D — passe o mouse ou arraste!">
    <div id="fallback" class="fallback-badge">
      <div style="font-size:56px;">🐕</div>
      <div>Inspetor Caramelo</div>
    </div>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>
  <script>
  (function() {{
    const stage = document.getElementById("stage");
    const mood = stage.dataset.mood || "foco";
    const items = new Set((stage.dataset.items || "").split(",").filter(Boolean));
    const size = {tamanho};

    if (typeof THREE === "undefined") {{
      document.getElementById("fallback").style.display = "flex";
      return;
    }}

    const renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: true }});
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(size, size);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.14;
    stage.appendChild(renderer.domElement);

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 100);
    camera.position.set(0, 0.22, 5.45);
    camera.lookAt(0, 0.06, 0);

    // Iluminação 3 pontos estilo estúdio 3D
    const ambient = new THREE.HemisphereLight(0xfff4e0, 0x1e293b, 1.05);
    scene.add(ambient);

    const keyLight = new THREE.DirectionalLight(0xffffff, 1.65);
    keyLight.position.set(3.2, 4.5, 4.8);
    scene.add(keyLight);

    const rimColor = items.has("aura_dourada")
      ? 0xfacc15
      : (mood === "feliz" ? 0x22c55e : (mood === "alerta" ? 0xf59e0b : 0x38bdf8));
    const rimLight = new THREE.DirectionalLight(rimColor, 1.9);
    rimLight.position.set(-3.5, 2.2, -2.5);
    scene.add(rimLight);

    const fillLight = new THREE.PointLight(rimColor, 0.9, 8);
    fillLight.position.set(0, -1.2, 2.8);
    scene.add(fillLight);

    // Materiais PBR
    const furMat = new THREE.MeshStandardMaterial({{ color: 0xe89838, roughness: 0.58, metalness: 0.04 }});
    const earMat = new THREE.MeshStandardMaterial({{ color: 0xb86218, roughness: 0.65, metalness: 0.02 }});
    const muzzleMat = new THREE.MeshStandardMaterial({{ color: 0xfde4be, roughness: 0.62, metalness: 0.02 }});
    const noseMat = new THREE.MeshStandardMaterial({{ color: 0x1c1512, roughness: 0.16, metalness: 0.12 }});
    const eyeMat = new THREE.MeshStandardMaterial({{ color: 0x0d0b0a, roughness: 0.08, metalness: 0.2 }});
    const whiteMat = new THREE.MeshStandardMaterial({{ color: 0xffffff, roughness: 0.2, metalness: 0.0 }});
    const browMat = new THREE.MeshStandardMaterial({{ color: 0x6b380e, roughness: 0.65 }});
    const jacketMat = new THREE.MeshStandardMaterial({{ color: 0x172d4f, roughness: 0.48, metalness: 0.12 }});
    const capMat = new THREE.MeshStandardMaterial({{ color: 0x132238, roughness: 0.42, metalness: 0.15 }});
    const visorMat = new THREE.MeshStandardMaterial({{ color: 0x090f1a, roughness: 0.18, metalness: 0.35 }});
    const goldMat = new THREE.MeshStandardMaterial({{ color: 0xfacc15, roughness: 0.2, metalness: 0.88, emissive: 0x713f12, emissiveIntensity: 0.2 }});
    const pinkMat = new THREE.MeshStandardMaterial({{ color: 0xfb7185, roughness: 0.45 }});
    const mouthDarkMat = new THREE.MeshStandardMaterial({{ color: 0x4c1d1d, roughness: 0.6 }});

    // Sombra suave no chão
    const shadow = new THREE.Mesh(
      new THREE.CircleGeometry(0.95, 32),
      new THREE.MeshBasicMaterial({{ color: 0x020617, transparent: true, opacity: 0.55 }})
    );
    shadow.rotation.x = -Math.PI / 2;
    shadow.position.y = -1.42;
    scene.add(shadow);

    // Anel luminoso atrás do mascote
    const auraRing = new THREE.Mesh(
      new THREE.TorusGeometry(1.42, 0.032, 16, 64),
      new THREE.MeshBasicMaterial({{ color: rimColor, transparent: true, opacity: 0.38 }})
    );
    auraRing.position.set(0, 0.08, -0.95);
    scene.add(auraRing);

    // === ACESSÓRIO 3D: AURA DOURADA LENDÁRIA ===
    let goldenAuraGroup = null;
    if (items.has("aura_dourada")) {{
      goldenAuraGroup = new THREE.Group();
      goldenAuraGroup.position.set(0, 0.05, -0.45);
      const ringA = new THREE.Mesh(new THREE.TorusGeometry(1.56, 0.045, 16, 64), goldMat);
      const ringB = new THREE.Mesh(new THREE.TorusGeometry(1.30, 0.028, 12, 48), goldMat);
      ringB.rotation.x = 0.6;
      goldenAuraGroup.add(ringA, ringB);
      for (let i = 0; i < 6; i++) {{
        const spark = new THREE.Mesh(new THREE.OctahedronGeometry(0.11, 0), goldMat);
        const a = (i / 6) * Math.PI * 2;
        spark.position.set(Math.cos(a) * 1.56, Math.sin(a) * 1.56, 0.15);
        goldenAuraGroup.add(spark);
      }}
      scene.add(goldenAuraGroup);
    }}

    const hero = new THREE.Group();
    scene.add(hero);

    // === CORPO / JAQUETA TÁTICA PC-SP ===
    const torso = new THREE.Mesh(new THREE.CylinderGeometry(0.56, 0.78, 1.05, 32), jacketMat);
    torso.position.set(0, -0.82, 0);
    hero.add(torso);

    const shirt = new THREE.Mesh(new THREE.ConeGeometry(0.32, 0.42, 3), whiteMat);
    shirt.rotation.x = Math.PI;
    shirt.position.set(0, -0.45, 0.45);
    hero.add(shirt);

    const tie = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.36, 0.06), visorMat);
    tie.position.set(0, -0.56, 0.58);
    hero.add(tie);

    const chestBadge = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.14, 0.07, 6), goldMat);
    chestBadge.rotation.x = Math.PI / 2;
    chestBadge.position.set(0.33, -0.64, 0.60);
    hero.add(chestBadge);

    for (const s of [-1, 1]) {{
      const ep = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.07, 0.16), capMat);
      ep.position.set(s * 0.52, -0.34, 0);
      ep.rotation.z = -s * 0.28;
      hero.add(ep);
    }}

    // === ACESSÓRIO 3D: COLETE BALÍSTICO PC-SP ===
    if (items.has("colete_pcsp")) {{
      const vestMat = new THREE.MeshStandardMaterial({{ color: 0x0f172a, roughness: 0.38, metalness: 0.28 }});
      const vestPlate = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.80, 0.74, 24), vestMat);
      vestPlate.position.set(0, -0.86, 0.03);
      hero.add(vestPlate);

      const stripeGold = new THREE.Mesh(new THREE.BoxGeometry(0.66, 0.10, 0.08), goldMat);
      stripeGold.position.set(0, -0.76, 0.72);
      hero.add(stripeGold);

      for (const s of [-1, 1]) {{
        const pouch = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.24, 0.14), capMat);
        pouch.position.set(s * 0.34, -1.04, 0.68);
        hero.add(pouch);
      }}
      chestBadge.position.set(0.34, -0.60, 0.72);
    }}

    // === CABEÇA 3D ===
    const head = new THREE.Group();
    head.position.set(0, 0.28, 0);
    hero.add(head);

    const cranium = new THREE.Mesh(new THREE.SphereGeometry(0.84, 36, 36), furMat);
    cranium.scale.set(1.06, 0.96, 0.96);
    head.add(cranium);

    const muzzle = new THREE.Mesh(new THREE.SphereGeometry(0.45, 28, 28), muzzleMat);
    muzzle.scale.set(1.18, 0.80, 0.86);
    muzzle.position.set(0, -0.20, 0.58);
    head.add(muzzle);

    const nose = new THREE.Mesh(new THREE.SphereGeometry(0.16, 24, 24), noseMat);
    nose.scale.set(1.26, 0.82, 0.85);
    nose.position.set(0, -0.02, 0.96);
    head.add(nose);

    const eyesGroup = new THREE.Group();
    head.add(eyesGroup);
    const eyeSockets = [];
    for (const s of [-1, 1]) {{
      const eg = new THREE.Group();
      eg.position.set(s * 0.31, 0.14, 0.72);
      if (mood === "feliz") {{
        const arc = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.036, 12, 24, Math.PI), eyeMat);
        eg.add(arc);
        const blush = new THREE.Mesh(new THREE.SphereGeometry(0.11, 16, 16), pinkMat);
        blush.scale.set(1.25, 0.65, 0.4);
        blush.position.set(s * 0.18, -0.18, -0.06);
        eg.add(blush);
      }} else {{
        const ball = new THREE.Mesh(new THREE.SphereGeometry(0.145, 24, 24), eyeMat);
        eg.add(ball);
        const shine1 = new THREE.Mesh(new THREE.SphereGeometry(0.044, 12, 12), whiteMat);
        shine1.position.set(0.045, 0.05, 0.12);
        eg.add(shine1);
        const shine2 = new THREE.Mesh(new THREE.SphereGeometry(0.02, 10, 10), whiteMat);
        shine2.position.set(-0.04, -0.045, 0.125);
        eg.add(shine2);
      }}
      eyesGroup.add(eg);
      eyeSockets.push(eg);
    }}

    // === ACESSÓRIO 3D: ÓCULOS ESCUROS TÁTICOS ===
    if (items.has("oculos_taticos")) {{
      const shades = new THREE.Group();
      shades.position.set(0, 0.14, 0.86);
      const lensMat = new THREE.MeshStandardMaterial({{
        color: 0x090d16,
        roughness: 0.06,
        metalness: 0.92,
        emissive: 0x0ea5e9,
        emissiveIntensity: 0.18
      }});
      const frameMat = new THREE.MeshStandardMaterial({{ color: 0x334155, roughness: 0.25, metalness: 0.8 }});
      for (const s of [-1, 1]) {{
        const lens = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.26, 0.06), lensMat);
        lens.position.set(s * 0.30, 0, 0);
        const rim = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.30, 0.04), frameMat);
        rim.position.set(s * 0.30, 0, -0.02);
        const arm = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.05, 0.56), frameMat);
        arm.position.set(s * 0.53, 0.04, -0.26);
        shades.add(rim, lens, arm);
      }}
      const bridge = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.06, 0.05), goldMat);
      bridge.position.set(0, 0.04, 0);
      shades.add(bridge);
      head.add(shades);
    }}

    for (const s of [-1, 1]) {{
      const brow = new THREE.Mesh(new THREE.CapsuleGeometry(0.042, 0.22, 8, 12), browMat);
      brow.rotation.z = Math.PI / 2;
      if (mood === "alerta") {{
        brow.position.set(s * 0.31, 0.35, 0.75);
        brow.rotation.z = Math.PI / 2 + s * 0.34;
      }} else if (mood === "feliz") {{
        brow.position.set(s * 0.31, 0.38, 0.73);
        brow.rotation.z = Math.PI / 2 - s * 0.18;
      }} else {{
        brow.position.set(s * 0.31, 0.35, 0.74);
        brow.rotation.z = Math.PI / 2 - s * 0.10;
      }}
      head.add(brow);
    }}

    if (mood === "feliz") {{
      const smile = new THREE.Mesh(new THREE.SphereGeometry(0.18, 20, 16), mouthDarkMat);
      smile.scale.set(1.25, 0.85, 0.5);
      smile.position.set(0, -0.32, 0.86);
      head.add(smile);
      const tongue = new THREE.Mesh(new THREE.SphereGeometry(0.11, 16, 16), pinkMat);
      tongue.scale.set(1.0, 1.15, 0.65);
      tongue.position.set(0, -0.40, 0.91);
      head.add(tongue);
    }} else if (mood === "alerta") {{
      const stern = new THREE.Mesh(new THREE.CapsuleGeometry(0.028, 0.22, 8, 12), browMat);
      stern.rotation.z = Math.PI / 2;
      stern.position.set(0, -0.31, 0.90);
      head.add(stern);
    }} else {{
      const grin = new THREE.Mesh(new THREE.TorusGeometry(0.14, 0.028, 12, 24, Math.PI), browMat);
      grin.rotation.z = Math.PI;
      grin.position.set(0, -0.23, 0.89);
      head.add(grin);
    }}

    // Orelhas caramelo
    const earLeft = new THREE.Group();
    earLeft.position.set(-0.82, 0.26, -0.04);
    const earMeshL = new THREE.Mesh(new THREE.CapsuleGeometry(0.22, 0.56, 12, 16), earMat);
    earMeshL.scale.set(0.86, 1.0, 0.56);
    earMeshL.position.set(-0.08, -0.28, 0);
    earMeshL.rotation.z = -0.22;
    earLeft.add(earMeshL);
    head.add(earLeft);

    const earRight = new THREE.Group();
    earRight.position.set(0.82, 0.26, -0.04);
    const earMeshR = new THREE.Mesh(new THREE.CapsuleGeometry(0.22, 0.56, 12, 16), earMat);
    earMeshR.scale.set(0.86, 1.0, 0.56);
    earMeshR.position.set(0.08, -0.28, 0);
    earMeshR.rotation.z = 0.22;
    earRight.add(earMeshR);
    head.add(earRight);

    // Quepe Tático PC-SP 3D
    const capGroup = new THREE.Group();
    capGroup.position.set(0, 0.66, -0.02);
    capGroup.rotation.x = -0.08;
    head.add(capGroup);

    const capBase = new THREE.Mesh(new THREE.CylinderGeometry(0.75, 0.78, 0.30, 32), capMat);
    capBase.position.y = 0.06;
    capGroup.add(capBase);

    const capTop = new THREE.Mesh(new THREE.CylinderGeometry(0.86, 0.74, 0.16, 32), capMat);
    capTop.position.y = 0.26;
    capGroup.add(capTop);

    const capVisor = new THREE.Mesh(new THREE.CylinderGeometry(0.82, 0.84, 0.07, 32, 1, false, -Math.PI * 0.45, Math.PI * 0.9), visorMat);
    capVisor.position.set(0, -0.06, 0.24);
    capVisor.rotation.x = 0.14;
    capGroup.add(capVisor);

    const capBadge = new THREE.Mesh(new THREE.OctahedronGeometry(0.16, 0), goldMat);
    capBadge.scale.set(0.95, 1.15, 0.45);
    capBadge.position.set(0, 0.14, 0.77);
    capGroup.add(capBadge);

    // Patas e props 3D por humor
    const pawLeft = new THREE.Mesh(new THREE.CapsuleGeometry(0.17, 0.36, 10, 14), furMat);
    const pawRight = new THREE.Mesh(new THREE.CapsuleGeometry(0.17, 0.36, 10, 14), furMat);
    hero.add(pawLeft, pawRight);

    let propGroup = new THREE.Group();
    hero.add(propGroup);

    if (mood === "feliz") {{
      pawLeft.position.set(-0.88, -0.45, 0.32);
      pawLeft.rotation.z = 0.75;
      pawRight.position.set(0.88, -0.45, 0.32);
      pawRight.rotation.z = -0.75;

      const starColors = [0xfacc15, 0x4ade80, 0x38bdf8, 0xfacc15];
      for (let i = 0; i < 4; i++) {{
        const star = new THREE.Mesh(
          new THREE.OctahedronGeometry(0.14, 0),
          new THREE.MeshStandardMaterial({{ color: starColors[i], roughness: 0.2, metalness: 0.75, emissive: starColors[i], emissiveIntensity: 0.3 }})
        );
        const ang = (i / 4) * Math.PI * 2;
        star.position.set(Math.cos(ang) * 1.45, 0.45 + (i % 2) * 0.35, Math.sin(ang) * 0.75);
        propGroup.add(star);
      }}
    }} else if (mood === "alerta") {{
      pawLeft.position.set(-0.24, -0.78, 0.68);
      pawLeft.rotation.z = 1.28;
      pawRight.position.set(0.24, -0.84, 0.72);
      pawRight.rotation.z = -1.28;

      const alertDisc = new THREE.Mesh(
        new THREE.CylinderGeometry(0.30, 0.30, 0.12, 24),
        new THREE.MeshStandardMaterial({{ color: 0xef4444, roughness: 0.25, emissive: 0x991b1b, emissiveIntensity: 0.4 }})
      );
      alertDisc.rotation.x = Math.PI / 2;
      const exclBar = new THREE.Mesh(new THREE.CapsuleGeometry(0.045, 0.16, 6, 10), whiteMat);
      exclBar.position.set(0, 0.06, 0.08);
      const exclDot = new THREE.Mesh(new THREE.SphereGeometry(0.045, 10, 10), whiteMat);
      exclDot.position.set(0, -0.11, 0.08);
      propGroup.add(alertDisc, exclBar, exclDot);
      propGroup.position.set(1.12, 0.96, 0.42);
    }} else {{
      pawLeft.position.set(-0.74, -0.84, 0.42);
      pawLeft.rotation.z = 0.22;
      pawRight.position.set(0.76, -0.62, 0.58);
      pawRight.rotation.z = -0.55;

      const loupeRing = new THREE.Mesh(new THREE.TorusGeometry(0.30, 0.06, 14, 32), goldMat);
      const loupeGlass = new THREE.Mesh(
        new THREE.CylinderGeometry(0.28, 0.28, 0.03, 24),
        new THREE.MeshPhysicalMaterial({{ color: 0x38bdf8, transparent: true, opacity: 0.35, roughness: 0.05, metalness: 0.1 }})
      );
      loupeGlass.rotation.x = Math.PI / 2;
      const loupeHandle = new THREE.Mesh(
        new THREE.CapsuleGeometry(0.055, 0.36, 8, 12),
        new THREE.MeshStandardMaterial({{ color: 0x78350f, roughness: 0.45 }})
      );
      loupeHandle.position.set(0.26, -0.30, 0);
      loupeHandle.rotation.z = 0.72;
      propGroup.add(loupeRing, loupeGlass, loupeHandle);
      propGroup.position.set(0.95, -0.24, 0.85);
    }}

    // === ACESSÓRIO 3D: CANECA CAFÉ & EDITAL ===
    const steamPuffs = [];
    if (items.has("caneca_cafe")) {{
      const mugGroup = new THREE.Group();
      mugGroup.position.set(-1.05, -0.62, 0.78);
      const mugMat = new THREE.MeshStandardMaterial({{ color: 0xf8fafc, roughness: 0.25, metalness: 0.1 }});
      const coffeeMat = new THREE.MeshStandardMaterial({{ color: 0x3b1d0b, roughness: 0.2 }});
      const mugBody = new THREE.Mesh(new THREE.CylinderGeometry(0.20, 0.18, 0.32, 24), mugMat);
      const coffeeTop = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.02, 20), coffeeMat);
      coffeeTop.position.y = 0.155;
      const mugHandle = new THREE.Mesh(new THREE.TorusGeometry(0.11, 0.032, 10, 20, Math.PI), mugMat);
      mugHandle.rotation.z = Math.PI / 2;
      mugHandle.position.set(-0.20, 0, 0);
      const mugBand = new THREE.Mesh(new THREE.CylinderGeometry(0.205, 0.195, 0.08, 24), goldMat);
      mugGroup.add(mugBody, coffeeTop, mugHandle, mugBand);

      const steamMat = new THREE.MeshBasicMaterial({{ color: 0xe2e8f0, transparent: true, opacity: 0.5 }});
      for (let i = 0; i < 3; i++) {{
        const puff = new THREE.Mesh(new THREE.SphereGeometry(0.055, 10, 10), steamMat);
        puff.position.set((i - 1) * 0.06, 0.25 + i * 0.12, 0);
        mugGroup.add(puff);
        steamPuffs.push({{ mesh: puff, offset: i * 1.4 }});
      }}
      hero.add(mugGroup);
    }}

    // Interatividade mouse
    let targetX = 0;
    let targetY = 0;
    let dragRotY = 0;
    let isDragging = false;
    let prevMouseX = 0;

    stage.addEventListener("pointermove", (e) => {{
      const rect = stage.getBoundingClientRect();
      const nx = ((e.clientX - rect.left) / rect.width) * 2 - 1;
      const ny = ((e.clientY - rect.top) / rect.height) * 2 - 1;
      targetX = nx * 0.32;
      targetY = ny * 0.20;
      if (isDragging) {{
        dragRotY += (e.clientX - prevMouseX) * 0.015;
        prevMouseX = e.clientX;
      }}
    }});
    stage.addEventListener("pointerdown", (e) => {{
      isDragging = true;
      prevMouseX = e.clientX;
    }});
    window.addEventListener("pointerup", () => {{ isDragging = false; }});
    stage.addEventListener("pointerleave", () => {{
      targetX = 0;
      targetY = 0;
    }});

    const clock = new THREE.Clock();
    function animate() {{
      requestAnimationFrame(animate);
      const t = clock.getElapsedTime();

      const bob = Math.sin(t * (mood === "feliz" ? 3.8 : 2.2)) * (mood === "feliz" ? 0.11 : 0.06);
      hero.position.y = bob;
      shadow.scale.setScalar(1.0 - bob * 0.45);

      if (!isDragging) {{
        dragRotY *= 0.94;
      }}
      hero.rotation.y += ((Math.sin(t * 1.1) * 0.12 + targetX * 0.55 + dragRotY) - hero.rotation.y) * 0.1;

      const headIdleY = mood === "alerta" ? Math.sin(t * 3.2) * 0.09 : Math.sin(t * 1.5) * 0.06;
      head.rotation.y += ((targetX + headIdleY) - head.rotation.y) * 0.12;
      head.rotation.x += ((targetY + Math.sin(t * 2.0) * 0.03) - head.rotation.x) * 0.12;

      earLeft.rotation.z = Math.sin(t * 2.8) * 0.07;
      earRight.rotation.z = -Math.sin(t * 2.8) * 0.07;

      if (mood !== "feliz") {{
        const blinkCycle = t % 4.0;
        const eyeScaleY = (blinkCycle > 3.82 && blinkCycle < 3.96) ? 0.1 : 1.0;
        for (const eg of eyeSockets) {{
          eg.scale.y = eyeScaleY;
        }}
      }}

      auraRing.rotation.z = t * 0.35;
      if (goldenAuraGroup) {{
        goldenAuraGroup.rotation.z = -t * 0.8;
        goldenAuraGroup.rotation.y = Math.sin(t * 1.2) * 0.25;
      }}
      for (const sp of steamPuffs) {{
        const phase = (t * 0.9 + sp.offset) % 1.0;
        sp.mesh.position.y = 0.22 + phase * 0.42;
        sp.mesh.scale.setScalar(0.6 + phase * 0.7);
      }}

      if (mood === "feliz") {{
        propGroup.rotation.y = t * 1.4;
        pawLeft.rotation.z = 0.75 + Math.sin(t * 6.5) * 0.18;
        pawRight.rotation.z = -0.75 - Math.sin(t * 6.5) * 0.18;
      }} else if (mood === "alerta") {{
        const s = 1.0 + Math.sin(t * 5.0) * 0.12;
        propGroup.scale.setScalar(s);
        propGroup.rotation.y = Math.sin(t * 2.4) * 0.25;
      }} else {{
        propGroup.rotation.z = Math.sin(t * 2.2) * 0.14;
        propGroup.position.y = -0.24 + Math.sin(t * 2.2) * 0.05;
      }}

      renderer.render(scene, camera);
    }}
    animate();
  }})();
  </script>
</body>
</html>"""

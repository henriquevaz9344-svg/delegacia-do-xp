"""Mascote 3D interativo em WebGL (Three.js) — Inspetor Caramelo (PC-SP)."""

from __future__ import annotations


def render_inspetor_caramelo_html(humor: str = "foco", tamanho: int = 176) -> str:
    """Retorna documento HTML+Three.js autocontido renderizando o Inspetor Caramelo em 3D.

    Inclui iluminação PBR, animações 60fps (flutuação, piscar, mexer orelhas,
    interação com o mouse) e props 3D específicos para cada humor ('feliz', 'foco', 'alerta'),
    com fallback SVG automático caso esteja sem conexão com a CDN do Three.js.
    """
    humor_valido = humor if humor in ("feliz", "foco", "alerta") else "foco"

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
  <div id="stage" data-mood="{humor_valido}" title="Inspetor Caramelo 3D — passe o mouse ou arraste!">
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
    const size = {tamanho};

    if (typeof THREE === "undefined") {{
      document.getElementById("fallback").style.display = "flex";
      return;
    }}

    // Renderer WebGL com antialiasing e fundo transparente sobre #0B0F19
    const renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: true }});
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(size, size);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.12;
    stage.appendChild(renderer.domElement);

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 100);
    camera.position.set(0, 0.22, 5.45);
    camera.lookAt(0, 0.06, 0);

    // Iluminação 3 pontos estilo estúdio Pixar / Duolingo 3D
    const ambient = new THREE.HemisphereLight(0xfff4e0, 0x1e293b, 1.05);
    scene.add(ambient);

    const keyLight = new THREE.DirectionalLight(0xffffff, 1.65);
    keyLight.position.set(3.2, 4.5, 4.8);
    scene.add(keyLight);

    const rimColor = mood === "feliz" ? 0x22c55e : (mood === "alerta" ? 0xf59e0b : 0x38bdf8);
    const rimLight = new THREE.DirectionalLight(rimColor, 1.8);
    rimLight.position.set(-3.5, 2.2, -2.5);
    scene.add(rimLight);

    const fillLight = new THREE.PointLight(rimColor, 0.85, 8);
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
    const goldMat = new THREE.MeshStandardMaterial({{ color: 0xfacc15, roughness: 0.22, metalness: 0.85, emissive: 0x713f12, emissiveIntensity: 0.15 }});
    const pinkMat = new THREE.MeshStandardMaterial({{ color: 0xfb7185, roughness: 0.45 }});
    const mouthDarkMat = new THREE.MeshStandardMaterial({{ color: 0x4c1d1d, roughness: 0.6 }});

    // Sombra suave no chão (escala conforme flutua)
    const shadowGeo = new THREE.CircleGeometry(0.95, 32);
    const shadowMat = new THREE.MeshBasicMaterial({{ color: 0x020617, transparent: true, opacity: 0.55 }});
    const shadow = new THREE.Mesh(shadowGeo, shadowMat);
    shadow.rotation.x = -Math.PI / 2;
    shadow.position.y = -1.42;
    scene.add(shadow);

    // Anel luminoso sutil atrás do mascote
    const auraRing = new THREE.Mesh(
      new THREE.TorusGeometry(1.42, 0.032, 16, 64),
      new THREE.MeshBasicMaterial({{ color: rimColor, transparent: true, opacity: 0.35 }})
    );
    auraRing.position.set(0, 0.08, -0.95);
    scene.add(auraRing);

    // Grupo principal do Inspetor Caramelo
    const hero = new THREE.Group();
    scene.add(hero);

    // === CORPO / JAQUETA TÁTICA PC-SP ===
    const torso = new THREE.Mesh(new THREE.CylinderGeometry(0.56, 0.78, 1.05, 32), jacketMat);
    torso.position.set(0, -0.82, 0);
    hero.add(torso);

    // Gola / camisa branca + gravata escura
    const shirt = new THREE.Mesh(new THREE.ConeGeometry(0.32, 0.42, 3), whiteMat);
    shirt.rotation.x = Math.PI;
    shirt.position.set(0, -0.45, 0.45);
    hero.add(shirt);

    const tie = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.36, 0.06), visorMat);
    tie.position.set(0, -0.56, 0.58);
    hero.add(tie);

    // Distintivo dourado 3D no peito
    const chestBadge = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.14, 0.07, 6), goldMat);
    chestBadge.rotation.x = Math.PI / 2;
    chestBadge.position.set(0.33, -0.64, 0.60);
    hero.add(chestBadge);

    // Ombreiras táticas
    for (const s of [-1, 1]) {{
      const ep = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.07, 0.16), capMat);
      ep.position.set(s * 0.52, -0.34, 0);
      ep.rotation.z = -s * 0.28;
      hero.add(ep);
    }}

    // === CABEÇA 3D (pivot para olhar para o mouse) ===
    const head = new THREE.Group();
    head.position.set(0, 0.28, 0);
    hero.add(head);

    const cranium = new THREE.Mesh(new THREE.SphereGeometry(0.84, 36, 36), furMat);
    cranium.scale.set(1.06, 0.96, 0.96);
    head.add(cranium);

    // Focinho creme 3D
    const muzzle = new THREE.Mesh(new THREE.SphereGeometry(0.45, 28, 28), muzzleMat);
    muzzle.scale.set(1.18, 0.80, 0.86);
    muzzle.position.set(0, -0.20, 0.58);
    head.add(muzzle);

    // Nariz preto brilhante
    const nose = new THREE.Mesh(new THREE.SphereGeometry(0.16, 24, 24), noseMat);
    nose.scale.set(1.26, 0.82, 0.85);
    nose.position.set(0, -0.02, 0.96);
    head.add(nose);

    // Olhos 3D expressivos
    const eyesGroup = new THREE.Group();
    head.add(eyesGroup);
    const eyeSockets = [];
    for (const s of [-1, 1]) {{
      const eg = new THREE.Group();
      eg.position.set(s * 0.31, 0.14, 0.72);
      if (mood === "feliz") {{
        // Olhos felizes em arco 3D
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

    // Sobrancelhas 3D por humor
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

    // Boca 3D por humor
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

    // Orelhas caramelo caidinhas com pivô animado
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

    // === QUEPE TÁTICO PC-SP 3D ===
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

    // === PATAS E PROPS 3D POR HUMOR ===
    const pawLeft = new THREE.Mesh(new THREE.CapsuleGeometry(0.17, 0.36, 10, 14), furMat);
    const pawRight = new THREE.Mesh(new THREE.CapsuleGeometry(0.17, 0.36, 10, 14), furMat);
    hero.add(pawLeft, pawRight);

    let propGroup = new THREE.Group();
    hero.add(propGroup);

    if (mood === "feliz") {{
      // Patas erguidas comemorando
      pawLeft.position.set(-0.88, -0.45, 0.32);
      pawLeft.rotation.z = 0.75;
      pawRight.position.set(0.88, -0.45, 0.32);
      pawRight.rotation.z = -0.75;

      // Estrelas 3D douradas e verdes orbitando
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
      // Patas cruzadas cobrando estudo
      pawLeft.position.set(-0.24, -0.78, 0.68);
      pawLeft.rotation.z = 1.28;
      pawRight.position.set(0.24, -0.84, 0.72);
      pawRight.rotation.z = -1.28;

      // Emblema 3D de alerta (!) pulsante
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
      // Foco: segurando lupa dourada 3D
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

    // Interatividade com o mouse (olhar 3D + rotação por arraste)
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

    // Loop de animação 60fps
    const clock = new THREE.Clock();
    function animate() {{
      requestAnimationFrame(animate);
      const t = clock.getElapsedTime();

      // Flutuação suave + respiração
      const bob = Math.sin(t * (mood === "feliz" ? 3.8 : 2.2)) * (mood === "feliz" ? 0.11 : 0.06);
      hero.position.y = bob;
      shadow.scale.setScalar(1.0 - bob * 0.45);

      // Rotação suave + retorno elástico após arraste
      if (!isDragging) {{
        dragRotY *= 0.94;
      }}
      hero.rotation.y += ((Math.sin(t * 1.1) * 0.12 + targetX * 0.55 + dragRotY) - hero.rotation.y) * 0.1;

      // Cabeça acompanha mouse + leve movimento de personalidade
      const headIdleY = mood === "alerta" ? Math.sin(t * 3.2) * 0.09 : Math.sin(t * 1.5) * 0.06;
      head.rotation.y += ((targetX + headIdleY) - head.rotation.y) * 0.12;
      head.rotation.x += ((targetY + Math.sin(t * 2.0) * 0.03) - head.rotation.x) * 0.12;

      // Orelhas balançando
      earLeft.rotation.z = Math.sin(t * 2.8) * 0.07;
      earRight.rotation.z = -Math.sin(t * 2.8) * 0.07;

      // Piscar natural (para modos foco e alerta)
      if (mood !== "feliz") {{
        const blinkCycle = t % 4.0;
        const eyeScaleY = (blinkCycle > 3.82 && blinkCycle < 3.96) ? 0.1 : 1.0;
        for (const eg of eyeSockets) {{
          eg.scale.y = eyeScaleY;
        }}
      }}

      // Animações específicas dos props 3D
      auraRing.rotation.z = t * 0.35;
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

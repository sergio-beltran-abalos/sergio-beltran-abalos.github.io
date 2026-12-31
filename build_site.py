"""Render the Spanish and English portfolio pages with no third-party dependencies."""

from html import escape
from pathlib import Path
from case_studies import CASE_STUDIES, FONTS, clip, render_case

ROOT = Path(__file__).resolve().parent
GITHUB = "https://github.com/sergio-beltran-abalos"
LINKEDIN = "https://www.linkedin.com/in/sergio-beltran-abalos/"
ORCID = "https://orcid.org/0009-0000-4600-0039"
DEMO = "https://youtube.com/shorts/tFkdfhnoOUY?feature=share"
EMAIL = "mailto:sergio.beltran@utec.edu.pe"
SITE = "https://sergio-beltran-abalos.github.io/"


def choose(language, spanish, english):
    return spanish if language == "es" else english


PROJECTS = [
    {
        "image": "humanoid-soccer", "clip": "humanoid-soccer", "card_clip": "humanoid-box", "detail_image": None, "repo": "humanoid-classical-control",
        "category": ("Simulación · PyBullet", "Simulation · PyBullet"), "filters": "robotics",
        "title": ("Control de cuerpo completo basado en modelo para robots humanoides", "Model-based whole-body control of humanoid robots"),
        "description": ("Programé en Python el equilibrio, la caminata, la visión y el control de fuerza de cuatro humanoides en PyBullet, con métodos basados en modelo. Uno encuentra una pelota con su cámara y la patea al arco; otro traslada una caja de 3 kg.",
                        "I programmed balance, walking, vision and force control for four humanoids in PyBullet using model-based methods. One finds a ball with its camera and kicks it into the goal; another carries a 3 kg box."),
        "metrics": [("20 de 20", "20 of 20", "Caminatas sin caer (H1‑2)", "Walks without falling (H1‑2)"), ("7,0 px", "7.0 px", "Error al seguir la pelota (Hi)", "Ball-tracking error (Hi)")],
        "links": [("Pruebas", "Benchmark", GITHUB + "/humanoid-classical-control/tree/main/benchmark")],
        "tags": ["Python", "PyBullet", "Pinocchio", "HQP", "MPC"],
    },
    {
        "image": "plc", "detail_image": "plc-hmi", "repo": "plc-hmi-pneumatic-hydraulic-automation",
        "category": ("Automatización industrial", "Industrial automation"), "filters": "automation",
        "title": ("Control electroneumático y electrohidráulico con PLC/HMI", "Electropneumatic & electrohydraulic PLC/HMI control"),
        "description": ("Pusimos en marcha secuencias de hasta 8 grupos en bancos Festo con mi compañera de laboratorio, programando Ladder en TIA Portal y una HMI WinCC con escalamiento analógico de 0–10 V.",
                        "With my lab partner, I commissioned sequences of up to 8 groups on Festo benches by programming Ladder logic in TIA Portal and a WinCC HMI with 0–10 V analog scaling."),
        "metrics": [("8", "8", "Grupos de secuencia", "Sequence groups"), ("2", "2", "Pantallas HMI en WinCC", "WinCC HMI screens")],
        "detail": ("Validación en FluidSIM y puesta en marcha en bancos universitarios. Las redes Ladder SET/RESET, TON y CTU, el escalamiento NORM_X/SCALE_X y las dos pantallas WinCC KTP700 están documentados con evidencias originales.",
                   "Validated in FluidSIM and commissioned on university training benches. The SET/RESET, TON and CTU Ladder networks, NORM_X/SCALE_X scaling and two WinCC KTP700 screens are documented with original lab evidence."),
        "links": [("Evidencia de laboratorio", "Lab evidence", GITHUB + "/plc-hmi-pneumatic-hydraulic-automation/blob/main/docs/lab_evidence.md")],
        "tags": ["Siemens S7-1200", "TIA Portal", "WinCC", "PROFINET"],
    },
    {
        "image": "control", "clip": "manipulator-real", "detail_image": "control-result", "repo": "openmanipulator-x-intelligent-control",
        "category": ("Control inteligente", "Intelligent control"), "filters": "robotics research",
        "title": ("Control articular por corriente en OpenMANIPULATOR-X", "Current-based joint control on OpenMANIPULATOR-X"),
        "description": ("Logré 0,15 rad de RMSE en el robot físico (0,0459 rad en simulación) con el controlador PI por corriente que diseñé y optimicé con algoritmo genético, dentro de una comparación de seis estrategias.",
                        "Achieved 0.15 rad RMSE on the physical robot (0.0459 rad in simulation) with the current-based PI controller I designed and tuned with a genetic algorithm, within a six-strategy comparison."),
        "metrics": [("0,0459 rad", "0.0459 rad", "RMSE en simulación", "Simulation RMSE"), ("0,15 rad", "0.15 rad", "RMSE en hardware", "Hardware RMSE")],
        "detail": ("El equipo identificó la dinámica de cuatro juntas Dynamixel mediante NARX y evaluó seis controladores. Mi aporte se centró en el PI por corriente, con un lazo de 100 Hz y optimización genética.",
                   "The team identified four Dynamixel joint dynamics using NARX and evaluated six controllers. My contribution focused on the current-based PI baseline, with a 100 Hz control loop and genetic optimization."),
        "links": [("Modelos MATLAB", "MATLAB models", GITHUB + "/openmanipulator-x-intelligent-control/tree/main/matlab"), ("Pruebas físicas", "Hardware demos", GITHUB + "/openmanipulator-x-intelligent-control/tree/main/videos")],
        "tags": ["MATLAB/Simulink", "NARX", "GA-PI", "Dynamixel"],
    },
    {
        "image": "robot-station", "detail_image": "robot-vision", "repo": "4dof-pcb-screwing-manipulator",
        "category": ("Robótica y visión", "Robotics & vision"), "filters": "robotics",
        "title": ("Manipulador de 4 GDL para atornillado de PCB", "4-DOF manipulator for automated PCB screwing"),
        "description": ("Logramos 0,8 mm de error medio y ciclos de 15 s en el atornillado de PCB; lideré el control de alto nivel con ROS 2/micro-ROS, cinemática inversa DLS, trayectorias quínticas y visión OpenCV.",
                        "Our robot reached 0.8 mm mean error and 15 s cycles in PCB screwing; I led its high-level control with ROS 2/micro-ROS, DLS inverse kinematics, quintic trajectories and OpenCV vision."),
        "metrics": [("0,8 mm", "0.8 mm", "Error medio", "Mean position error"), ("15 s", "15 s", "Ciclo medio", "Average cycle"), ("50 Hz", "50 Hz", "Control distribuido", "Distributed control")],
        "detail": ("La arquitectura separa la planificación en ROS 2 Humble de la actuación embebida en ESP32. Las pruebas documentadas del prototipo reportaron 2 mm de error máximo y 100 % de detección de agujeros en las condiciones de la demostración. El repositorio reúne el URDF, código recuperado, diagramas y documentación del equipo.",
                   "The system separates ROS 2 Humble planning from ESP32 actuation. Documented prototype tests reported a maximum 2 mm error and 100% screw-hole detection under the demonstration conditions. The repository includes the URDF, recovered source, diagrams and team documentation."),
        "links": [("Código ROS 2", "ROS 2 source", GITHUB + "/4dof-pcb-screwing-manipulator/tree/main/ros2_ws"), ("Video del robot", "Robot video", DEMO)], "demo": DEMO,
        "tags": ["ROS 2", "ESP32", "OpenCV", "KiCad"],
    },
    {
        "image": "glove", "detail_image": "glove-poster", "repo": "soft-robotic-rehab-glove-ric",
        "category": ("Investigación en RIC", "RIC research"), "filters": "robotics research",
        "title": ("Guante robótico blando para rehabilitación", "Soft robotic glove for rehabilitation"),
        "description": ("Diseñé una arquitectura electrónica y neumática abierta de 10 canales para un guante de rehabilitación post-ACV, simulé su control en MATLAB/Simulink y contribuí a validar un actuador blando.",
                        "Designed an open 10-channel electronic and pneumatic architecture for a post-stroke rehabilitation glove, simulated its control in MATLAB/Simulink and helped validate a soft actuator."),
        "metrics": [("10", "10", "Canales de control", "Control channels"), ("~90", "~90", "Estudios revisados (PRISMA)", "Studies reviewed (PRISMA)")],
        "detail": ("El sistema utiliza Arduino, MOSFET, electroválvulas y actuadores de silicona. Se presentó en JOPICF 2026 (póster #1788455). La integración EEG-BCI es una línea futura de investigación.",
                   "The system uses Arduino, MOSFETs, solenoid valves and silicone actuators. It was presented at JOPICF 2026 (poster #1788455). EEG-BCI integration is a future research direction."),
        "links": [("Documentación de investigación", "Research documentation", GITHUB + "/soft-robotic-rehab-glove-ric/tree/main/docs")],
        "tags": [("Robótica blanda", "Soft robotics"), "Arduino", ("Neumática", "Pneumatics")],
    },
    {
        "image": "cubesat", "detail_image": None, "repo": "nexum-1u-cubesat-validation",
        "category": ("Instrumentación y validación", "Instrumentation & validation"), "filters": "research",
        "title": ("NEX-Sat — prototipo CubeSat 1U", "NEX-Sat — 1U CubeSat prototype"),
        "description": ("Nuestro prototipo de 553 g superó ensayos térmicos, de vibración (5,19 g) e impacto (23,7 g) sin daño estructural; ensamblé el chasis e implementé la adquisición Arduino a 100 Hz.",
                        "Our 553 g prototype passed thermal, vibration (5.19 g) and impact (23.7 g) tests without structural damage; I assembled the chassis and implemented 100 Hz Arduino data acquisition."),
        "metrics": [("5,19 g", "5.19 g", "Vibración", "Vibration"), ("23,7 g", "23.7 g", "Impacto", "Impact")],
        "detail": ("El prototipo se evaluó entre −1,5 °C y 51,6 °C, sin daño estructural observado después de los ensayos documentados. El equipo estuvo entre los 24 finalistas nacionales de CNPS de más de 200 participantes.",
                   "The prototype was tested from −1.5 °C to 51.6 °C, with no observed structural damage after the documented tests. Our team was among 24 national CNPS finalists out of 200+ participants."),
        "links": [], "tags": ["Arduino DAQ", "ESP32", "LoRa", "PSD"],
    },
]


def project_card(project, language, prefix):
    t = lambda pair: choose(language, *pair)
    title = t(project["title"])
    metrics = "".join(f'<div><strong>{escape(t((m[0], m[1])))}</strong><span>{escape(t((m[2], m[3])))}</span></div>' for m in project["metrics"])
    tags = "".join(f'<span>{escape(t(tag) if isinstance(tag, tuple) else tag)}</span>' for tag in project["tags"])
    links = [(choose(language, "Repositorio", "Repository"), GITHUB + "/" + project["repo"])] + [(choose(language, es, en), url) for es, en, url in project["links"]]
    links_html = "".join(f'<a class="text-link" href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(label)} <span aria-hidden="true">↗</span></a>' for label, url in links)
    detail_photo = f'<img src="{prefix}assets/{project["detail_image"]}.webp" alt="{escape(choose(language, "Evidencia del proyecto", "Project evidence"))}" loading="lazy">' if project["detail_image"] else ""
    case = CASE_STUDIES.get(project["repo"])
    if case:
        detail = f'<a class="case-link" href="projects/{case["slug"]}/">{choose(language, "Ver caso de estudio", "View case study")} <span aria-hidden="true">→</span></a>'
    else:
        detail = f'<details><summary>{choose(language, "Detalles del proyecto", "Project details")}</summary><div class="details-body"><p>{escape(t(project["detail"]))}</p>{detail_photo}</div></details>'
    if project.get("card_clip"):
        media = clip(f"{prefix}assets/{project['card_clip']}", title, language)
    else:
        media = f'<img src="{prefix}assets/{project["image"]}-card.webp" alt="{escape(title)}" loading="lazy">'
    if project.get("demo"):
        media += f'<a class="play-demo" href="{escape(project["demo"])}" target="_blank" rel="noopener noreferrer"><span aria-hidden="true">▶</span> {choose(language, "Ver en video", "Watch video")}</a>'
    return f'''<article class="project" data-category="{project['filters']}">
      <div class="project-photo">{media}<span class="photo-label">{escape(t(project['category']))}</span></div>
      <div class="project-content"><h3>{escape(title)}</h3><p>{escape(t(project['description']))}</p><div class="project-metrics">{metrics}</div>
      <div class="tags">{tags}</div>{detail}<div class="project-links">{links_html}</div></div>
    </article>'''


def render(language):
    tr = lambda es, en: choose(language, es, en)
    prefix = "" if language == "es" else "../"
    lang = language.upper()
    cards = "\n".join(project_card(project, language, prefix) for project in PROJECTS)
    title = tr("Sergio Beltran Abalos | Portafolio de Ingeniería Mecatrónica", "Sergio Beltran Abalos | Mechatronics Engineering Portfolio")
    description = tr("Portafolio de Sergio Beltran Abalos, presidente 2026 de IEEE RAS UTEC e investigador de pregrado. Proyectos de robótica, control, automatización e instrumentación.", "Portfolio of Sergio Beltran Abalos, 2026 IEEE RAS UTEC Chair and undergraduate researcher. Robotics, motion control, automation and instrumentation projects.")
    nav = (("experiencia", "Experiencia", "Experience"), ("proyectos", "Proyectos", "Projects"), ("formacion", "Formación", "Education"), ("contacto", "Contacto", "Contact"))
    nav_links = "".join(f'<a href="#{id}">{tr(es,en)}</a>' for id, es, en in nav)
    return f'''<!DOCTYPE html>
<html lang="{language}">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title><meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#f5f2ed"><meta property="og:title" content="{title}"><meta property="og:description" content="{escape(description)}"><meta property="og:type" content="website"><meta property="og:locale" content="{tr('es_PE','en_US')}"><meta property="og:locale:alternate" content="{tr('en_US','es_PE')}"><meta property="og:image" content="{SITE}assets/share-{language}.jpg?v=5"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{tr('Sergio Beltran Abalos, portafolio de ingeniería','Sergio Beltran Abalos, engineering portfolio')}"><meta property="og:url" content="{SITE}{'en/' if language == 'en' else ''}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}assets/share-{language}.jpg?v=5"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{escape(description)}">
  <link rel="canonical" href="{SITE}{'en/' if language == 'en' else ''}"><link rel="alternate" hreflang="es" href="{SITE}"><link rel="alternate" hreflang="en" href="{SITE}en/">
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="{prefix}styles.css?v=7"><script defer src="{prefix}script.js?v=6"></script>
</head>
<body>
  <a class="skip" href="#main">{tr('Saltar al contenido', 'Skip to content')}</a>
  <header class="header"><div class="nav-inner"><a class="wordmark" href="{prefix or './'}"><span class="brand-symbol">SB</span><span>Sergio Beltran<small>{tr('Ingeniería Mecatrónica', 'Mechatronics Engineering')}</small></span></a><nav aria-label="{tr('Navegación principal', 'Main navigation')}">{nav_links}</nav><div class="languages" aria-label="{tr('Idioma', 'Language')}"><a href="{prefix or './'}" lang="es" {'aria-current="page"' if language == 'es' else ''}>ES</a><a href="{prefix}en/" lang="en" {'aria-current="page"' if language == 'en' else ''}>EN</a></div></div></header>
  <main id="main">
    <section class="hero wrap"><div class="hero-copy"><div class="identity"><img src="{prefix}assets/portrait.webp" alt="Sergio Beltran Abalos" width="48" height="48"><span>{tr('Presidente 2026, IEEE RAS UTEC', '2026 Chair, IEEE RAS UTEC')}<small>{tr('Investigador de pregrado, RIC · UTEC', 'Undergraduate Researcher, RIC · UTEC')}</small></span></div>
      <h1>Sergio Beltran Abalos</h1><h2>{tr('Robótica, control y automatización industrial.', 'Robotics, control and industrial automation.')}</h2>
      <p>{tr('Estudio Ingeniería Mecatrónica en UTEC. Desarrollo y valido prototipos con ROS 2, control de movimiento, PLC Siemens y electrónica embebida.', 'I study Mechatronics Engineering at UTEC and develop and validate prototypes using ROS 2, motion control, Siemens PLCs and embedded electronics.')}</p>
      <div class="hero-actions"><a class="button primary" href="#proyectos">{tr('Explorar proyectos', 'Explore projects')} <span aria-hidden="true">↓</span></a><a class="button secondary" href="#contacto">{tr('Contactar', 'Get in touch')} <span aria-hidden="true">↗</span></a></div>
      <div class="hero-cv"><span>{tr('Descargar CV', 'Download CV')}</span><div><a href="{prefix}cv/Sergio_Beltran_Robotics_{lang}.pdf" download>{tr('Robótica y control', 'Robotics & control')} <b>PDF ↓</b></a><a href="{prefix}cv/Sergio_Beltran_CV_{lang}.pdf" download>{tr('Automatización', 'Automation')} <b>PDF ↓</b></a></div></div>
      <div class="hero-social"><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a><a href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub ↗</a><a href="{EMAIL}">{tr('Correo', 'Email')} ↗</a></div>
      <p class="availability"><span class="dot"></span>{tr('Lima, Perú · Prácticas desde enero de 2027', 'Lima, Peru · Internship availability from January 2027')}</p>
    </div>
      <div class="hero-media">
        <figure class="hero-main">{clip(prefix + 'assets/humanoid-soccer', tr('Un robot humanoide simulado busca una pelota con su cámara, camina y la patea', 'A simulated humanoid robot finds a ball with its camera, walks to it and kicks it'), language, eager=True)}<figcaption><a href="projects/humanoid-control/"><strong>{tr('Locomoción y visión en humanoides', 'Humanoid locomotion and vision')}</strong><span>{tr('Simulación en PyBullet', 'PyBullet simulation')} →</span></a></figcaption></figure>
        <figure>{clip(prefix + 'assets/manipulator-real', tr('OpenMANIPULATOR-X físico siguiendo trayectorias articulares', 'Physical OpenMANIPULATOR-X tracking joint trajectories'), language, eager=True)}<figcaption><a href="projects/openmanipulator-control/"><strong>{tr('Control por corriente', 'Current-based control')}</strong><span>{tr('Robot real', 'Real robot')} →</span></a></figcaption></figure>
        <figure><img src="{prefix}assets/robot-vision.webp" alt="{tr('Detección de agujeros de una PCB con visión computacional', 'Computer-vision detection of PCB screw holes')}"><figcaption><a href="projects/pcb-manipulator/"><strong>{tr('Visión para PCB', 'PCB vision')}</strong><span>{tr('Robot real', 'Real robot')} →</span></a></figcaption></figure>
      </div></section>
    <section class="quick-facts wrap" aria-label="{tr('Datos destacados', 'Highlights')}"><div><strong>{tr('0,8 mm', '0.8 mm')}</strong><span>{tr('Error medio en atornillado robótico de PCB', 'Mean error in robotic PCB screwing')}</span></div><div><strong>{tr('20 de 20', '20 of 20')}</strong><span>{tr('Caminatas del humanoide H1-2 sin caer, en simulación', 'H1-2 humanoid walks without falling, in simulation')}</span></div><div><strong>40+</strong><span>{tr('Iniciativas impulsadas en IEEE RAS UTEC, 2025', 'Initiatives led at IEEE RAS UTEC, 2025')}</span></div><div><strong>{tr('Quinto superior', 'Top 12.05%')}</strong><span>{tr('Mérito académico del semestre 2026-2', 'Academic standing in the 2026-2 term')}</span></div></section>
    <section class="experience" id="experiencia"><div class="wrap section"><div class="section-heading"><div><p class="eyebrow">{tr('Experiencia y comunidad', 'Experience & community')}</p><h2>{tr('Liderazgo e investigación', 'Leadership & research')}</h2></div><p>{tr('Además de desarrollar tecnología, coordino equipos, colaboro con organizaciones de ingeniería y participo en investigación experimental.', 'Alongside developing technical systems, I coordinate teams, collaborate with engineering organizations and contribute to experimental research.')}</p></div>
      <div class="experience-grid"><article class="experience-card"><img src="{prefix}assets/precision-team.webp" alt="{tr('Equipo y participantes de la Liga de Robótica Escolar en UTEC', 'Team and participants at the School Robotics League in UTEC')}" loading="lazy"><div><p class="eyebrow">2026 · IEEE RAS UTEC</p><h3>{tr('Presidente', 'Chair')}</h3><p>{tr('Lideré una directiva de 10 integrantes. Coordiné junto al equipo RAS la sede, la logística y la operación de la Liga de Robótica Escolar 2026 en UTEC con PRECISION y Let’s Go Robot.', 'I led a 10-member board. With the RAS team, I coordinated the UTEC venue, logistics and tournament operations for the 2026 School Robotics League alongside PRECISION and Let’s Go Robot.')}</p><ul><li>{tr('RAS LATAM 2026 · 11 capítulos/secciones de 7 países.', 'RAS LATAM 2026 · 11 chapters/sections across 7 countries.')}</li><li>{tr('Battle RAS 2026 · 20 equipos nacionales.', 'Battle RAS 2026 · 20 teams from across Peru.')}</li></ul><a class="text-link" href="https://events.vtools.ieee.org/m/596016" target="_blank" rel="noopener noreferrer">{tr('Registro del evento PRECISION', 'PRECISION event record')} ↗</a></div></article>
      <article class="experience-card research-card"><img src="{prefix}assets/glove-poster.webp" alt="{tr('Sergio presenta su póster de investigación de robótica blanda en JOPICF 2026', 'Sergio presents his soft robotics research poster at JOPICF 2026')}" loading="lazy"><div><p class="eyebrow">{tr('Abril 2025 — Actualidad', 'April 2025 — Present')}</p><h3>{tr('Investigador de pregrado · RIC UTEC', 'Undergraduate Researcher · RIC UTEC')}</h3><p>{tr('Desarrollo de sistemas electrónicos y neumáticos para robótica blanda orientada a rehabilitación. Presenté el trabajo del guante en JOPICF 2026.', 'Development of electronic and pneumatic systems for soft rehabilitation robotics. Presented the glove research at JOPICF 2026.')}</p><ul><li>{tr('Arquitectura abierta de 10 canales y validación de actuador.', 'Open 10-channel architecture and actuator bench validation.')}</li><li>{tr('Revisión sistemática PRISMA 2020 de ~90 estudios sobre mecanismos paralelos para rehabilitación y asistencia.', 'PRISMA 2020 systematic review of ~90 studies on parallel mechanisms for rehabilitation and assistance.')}</li></ul><a class="text-link" href="{ORCID}" target="_blank" rel="noopener noreferrer">ORCID ↗</a></div></article></div>
      <div class="past-roles"><div class="past-role"><span>2026</span><div><h3>Siemens Student Ambassador · UTEC</h3><p>{tr('Embajador estudiantil del programa voluntario de Siemens Digital Industries Software en UTEC, orientado a la difusión técnica entre estudiantes.', 'Student ambassador at UTEC for the Siemens Digital Industries Software volunteer program, focused on technical outreach among students.')}</p></div></div>
      <div class="past-role"><span>2025</span><div><h3>{tr('Director de Eventos e Imagen Institucional · IEEE RAS UTEC', 'Director of Events & Institutional Image · IEEE RAS UTEC')}</h3><p>{tr('Impulsé más de 40 iniciativas de robótica y tecnología para 100+ estudiantes de 6+ universidades. Premio Espíritu y Compromiso de IEEE RAS Perú.', 'Led 40+ robotics and technology initiatives for 100+ students across 6+ universities. IEEE RAS Peru Spirit & Commitment Award.')}</p></div></div></div>
    </div></section>
    <section class="section wrap" id="proyectos"><div class="section-heading"><div><p class="eyebrow">{tr('Portafolio técnico', 'Engineering portfolio')}</p><h2>{tr('Proyectos seleccionados', 'Selected projects')}</h2></div><p>{tr('Casos de estudio, mi contribución personal y resultados de las pruebas en robótica, control y automatización.', 'Case studies, my personal contribution and test results in robotics, control and automation.')}</p></div>
      <div class="filters" role="group" aria-label="{tr('Filtrar proyectos', 'Filter projects')}"><button type="button" class="active" data-filter="all" aria-pressed="true">{tr('Todos', 'All')}</button><button type="button" data-filter="robotics" aria-pressed="false">{tr('Robótica y control', 'Robotics & control')}</button><button type="button" data-filter="automation" aria-pressed="false">{tr('Automatización', 'Automation')}</button><button type="button" data-filter="research" aria-pressed="false">{tr('Investigación', 'Research')}</button></div><div class="project-grid">{cards}</div><p id="filter-status" class="sr-only" aria-live="polite"></p>
      <div class="other-work"><div class="other-head"><h3>{tr('Otros proyectos', 'Other projects')}</h3><a class="text-link" href="{GITHUB}?tab=repositories" target="_blank" rel="noopener noreferrer">{tr('Todo el código en GitHub', 'All code on GitHub')} ↗</a></div><div class="other-grid"><article><h4>{tr('Planta de ensamblaje automatizada', 'Automated assembly plant')}</h4><p>{tr('Línea virtual de transporte y pick-and-place con Factory I/O, lógica Ladder, neumática, vacío y diseño CAD en Fusion 360.', 'Virtual conveyor and pick-and-place line with Factory I/O, Ladder logic, pneumatics, vacuum and Fusion 360 CAD.')}</p><span class="minor">Factory I/O · Siemens S7-1200</span></article><article><h4>{tr('Plataforma robótica cuadrúpeda', 'Quadruped robotics platform')}</h4><p>{tr('Proyecto en desarrollo de IEEE RAS UTEC con AWS, combinando locomoción por aprendizaje por refuerzo y razonamiento de alto nivel.', 'Ongoing IEEE RAS UTEC project with AWS, combining reinforcement-learning locomotion and high-level reasoning.')}</p><span class="minor">{tr('En desarrollo', 'Ongoing')} · RL · Amazon Bedrock</span></article><article><h4>Aethera Pulse + Ruta</h4><p>{tr('Prototipo de servicios estudiantiles con un solucionador de horarios y evaluación con datos sintéticos.', 'Student services prototype with a scheduling solver and synthetic-data evaluation.')}</p><a class="text-link" href="{GITHUB}/aethera-m5" target="_blank" rel="noopener noreferrer">{tr('Repositorio', 'Repository')} ↗</a> <a class="text-link" href="https://youtu.be/JFBAkNGrbpo" target="_blank" rel="noopener noreferrer">Demo ↗</a></article><article><h4>{tr('Análisis de bienestar estudiantil UTEC', 'UTEC student wellbeing analysis')}</h4><p>{tr('Análisis estadístico en R/RStudio de 201 observaciones y 29 variables, con visualizaciones y un informe de resultados.', 'R/RStudio statistical analysis of 201 observations and 29 variables, with visualizations and a results report.')}</p><a class="text-link" href="{GITHUB}/utec-student-wellbeing-statistical-analysis" target="_blank" rel="noopener noreferrer">{tr('Repositorio', 'Repository')} ↗</a> <a class="text-link" href="{SITE}utec-student-wellbeing-statistical-analysis/" target="_blank" rel="noopener noreferrer">{tr('Informe', 'Report')} ↗</a></article></div></div>
    </section>
    <section id="formacion" class="section wrap"><div class="section-heading"><div><p class="eyebrow">{tr('Formación y competencias', 'Education & skills')}</p><h2>{tr('Base técnica', 'Technical foundation')}</h2></div></div><div class="education-grid"><article class="education"><p class="eyebrow">UTEC · Lima, {tr('Perú', 'Peru')}</p><h3>{tr('Ingeniería Mecatrónica', 'Mechatronics Engineering')}</h3><p>{tr('Graduación prevista: noviembre de 2027', 'Expected graduation: November 2027')}</p><div class="rank"><strong>{tr('Top 12,05 %', 'Top 12.05%')}</strong><span>{tr('Quinto superior · semestre 2026-2', 'Academic standing · 2026-2 term')}</span><p>{tr('97 de 805 · Promedio semestral: 16,25/20', '97 of 805 · Term GPA: 16.25/20')}</p></div><h4>{tr('Reconocimientos', 'Recognitions')}</h4><ul class="recognitions"><li>{tr('Finalista nacional CNPS · 24 de 200+', 'CNPS national finalist · 24 of 200+')}</li><li>{tr('Presentación de póster científico JOPICF 2026', 'JOPICF 2026 scientific poster presenter')}</li><li>{tr('Participación destacada UTEC ELMT 2026-1 · 2 proyectos', 'UTEC ELMT 2026-1 outstanding participation · 2 projects')}</li><li>{tr('Premio Espíritu y Compromiso · IEEE RAS Perú 2025', 'Spirit & Commitment Award · IEEE RAS Peru 2025')}</li></ul></article>
      <div class="skill-grid"><article><h3>{tr('Robótica y control', 'Robotics & control')}</h3><p>ROS 2 · micro-ROS · RViz2 · URDF · OpenCV · MATLAB/Simulink · PID · GA-PI · NARX</p></article><article><h3>{tr('Automatización industrial', 'Industrial automation')}</h3><p>Siemens S7-1200 · TIA Portal · Ladder · Structured Text · WinCC · PROFINET · Factory I/O · FluidSIM · Festo</p></article><article><h3>{tr('Sistemas embebidos', 'Embedded systems')}</h3><p>C/C++ · Python · Linux · ESP32 · ESP-IDF · Arduino · RTOS · UART · I²C · SPI · PWM</p></article><article><h3>{tr('Diseño y análisis', 'Design & analysis')}</h3><p>KiCad · Fusion 360 · Inventor · Git · R/RStudio · Power BI · Excel</p></article><article class="languages-card"><h3>{tr('Idiomas', 'Languages')}</h3><p>{tr('Español nativo · Inglés avanzado (TOEFL ITP, 2024)', 'Native Spanish · Advanced English (TOEFL ITP, 2024)')}</p></article></div></div></section>
    <section id="contacto" class="contact"><div class="wrap contact-grid"><div><p class="eyebrow">{tr('Contacto', 'Contact')}</p><h2>{tr('Conectemos.', 'Let’s connect.')}</h2><p>{tr('Me interesa contribuir a equipos de robótica, automatización, control y proyectos de ingeniería. Disponible para prácticas preprofesionales desde enero de 2027.', 'I am interested in contributing to robotics, automation, control and engineering project teams. Available for undergraduate internships from January 2027.')}</p><a class="email" href="{EMAIL}">sergio.beltran@utec.edu.pe <span aria-hidden="true">↗</span></a><div class="social-links"><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a><a href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub ↗</a><a href="{ORCID}" target="_blank" rel="noopener noreferrer">ORCID ↗</a><a href="{DEMO}" target="_blank" rel="noopener noreferrer">YouTube ↗</a></div></div><div class="download"><h3>{tr('Currículum vitae', 'Curriculum vitae')}</h3><p>{tr('Elige la especialidad y el idioma. Versiones PDF de una página.', 'Choose the discipline and language. One-page PDF versions.')}</p><div class="cv-group"><span>{tr('Robótica y control', 'Robotics & control')}</span><div><a class="button cv-button" href="{prefix}cv/Sergio_Beltran_Robotics_ES.pdf" download aria-label="{tr('CV de Robótica y Control en español','Robotics & Control CV in Spanish')}"><span>Español</span><span>PDF ↓</span></a><a class="button cv-button" href="{prefix}cv/Sergio_Beltran_Robotics_EN.pdf" download aria-label="{tr('CV de Robótica y Control en inglés','Robotics & Control CV in English')}"><span>English</span><span>PDF ↓</span></a></div></div><div class="cv-group"><span>{tr('Automatización industrial', 'Industrial automation')}</span><div><a class="button cv-button" href="{prefix}cv/Sergio_Beltran_CV_ES.pdf" download aria-label="{tr('CV de Automatización Industrial en español','Industrial Automation CV in Spanish')}"><span>Español</span><span>PDF ↓</span></a><a class="button cv-button" href="{prefix}cv/Sergio_Beltran_CV_EN.pdf" download aria-label="{tr('CV de Automatización Industrial en inglés','Industrial Automation CV in English')}"><span>English</span><span>PDF ↓</span></a></div></div></div></div></section>
  </main><footer class="footer"><div class="wrap"><span>© 2026 Sergio Beltran Abalos</span><a href="#main">{tr('Volver arriba', 'Back to top')} ↑</a></div></footer>
</body></html>'''


for language, path in [("es", ROOT / "index.html"), ("en", ROOT / "en" / "index.html")]:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(language), encoding="utf-8")
    language_root = path.parent
    for project in PROJECTS:
        case = CASE_STUDIES.get(project["repo"])
        if case:
            case_path = language_root / "projects" / case["slug"] / "index.html"
            case_path.parent.mkdir(parents=True, exist_ok=True)
            case_path.write_text(render_case(project, case, language), encoding="utf-8")

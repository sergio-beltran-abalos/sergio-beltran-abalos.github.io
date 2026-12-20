"""Content and rendering for the three detailed engineering case studies."""

from html import escape

GITHUB = "https://github.com/sergio-beltran-abalos"
SITE = "https://sergio-beltran-abalos.github.io/"


CASE_STUDIES = {
    "4dof-pcb-screwing-manipulator": {
        "slug": "pcb-manipulator", "year": "2026", "area": ("Robótica y visión", "Robotics & vision"),
        "intro": ("Un prototipo mecatrónico que combina visión, planificación cartesiana y actuación embebida para posicionar una herramienta de atornillado sobre una PCB.", "A mechatronic prototype combining vision, Cartesian planning and embedded actuation to position a fastening tool over a PCB."),
        "challenge": ("El reto fue lograr posicionamiento repetible en una celda compacta, con una cámara superior que detectara los agujeros y un manipulador físico de cuatro grados de libertad. El equipo integró el diseño mecánico, la electrónica y el control en un prototipo universitario.", "The challenge was repeatable positioning within a compact cell, with an overhead camera detecting holes and a physical four-degree-of-freedom manipulator. The team integrated mechanical design, electronics and control in a university prototype."),
        "contributions": [
            ("Diseñé la arquitectura de alto nivel en ROS 2 Humble, con cinemática directa e inversa DLS, transformaciones y trayectorias quínticas.", "I designed the ROS 2 Humble high-level architecture, including forward and DLS inverse kinematics, transformations and quintic trajectories."),
            ("Integré la detección de agujeros con OpenCV y el modelo URDF/RViz2 para visualizar las juntas del robot.", "I integrated OpenCV hole detection and the URDF/RViz2 model for joint visualization."),
            ("Integré el control del equipo con ESP32 mediante micro-ROS a 50 Hz y retroalimentación de posición.", "I integrated the team's controller with the ESP32 through micro-ROS at 50 Hz and joint-position feedback."),
        ],
        "steps": [
            (("Visión", "Vision"), ("Cámara superior · OpenCV · detección de agujeros", "Overhead camera · OpenCV · hole detection")),
            (("Planificación", "Planning"), ("ROS 2 · DLS · trayectorias · URDF/RViz2", "ROS 2 · DLS · trajectories · URDF/RViz2")),
            (("Actuación", "Actuation"), ("micro-ROS · ESP32 · juntas · realimentación", "micro-ROS · ESP32 · joints · feedback")),
        ],
        "validation": ("El prototipo reportó un error cartesiano medio de 0,8 mm (máximo de 2 mm), un ciclo de atornillado promedio de 15 s y detección del 100 % de los agujeros durante la demostración documentada. Las cifras corresponden a la configuración y las condiciones de esa demostración; los registros originales no especifican el número de ensayos o agujeros.", "The prototype reported a mean Cartesian positioning error of 0.8 mm (maximum 2 mm), an average fastening cycle of 15 s and 100% hole detection in the documented demonstration. These figures apply to that setup and demonstration conditions; the available original records do not specify the number of trials or holes."),
        "status": ("El repositorio contiene paquetes ROS 2, URDF, geometría, pruebas de simulación, nodo de visión y documentación. La calibración cámara-base, el firmware micro-ROS completo y la orquestación automática del ciclo están pendientes de recuperar.", "The repository contains ROS 2 packages, URDF, geometry, simulation checks, the vision node and documentation. Camera-to-base calibration, the full micro-ROS firmware and automatic cycle orchestration remain to be recovered."),
        "gallery": [
            ("robot-architecture", "Arquitectura distribuida de control ROS 2 y micro-ROS", "Distributed ROS 2 and micro-ROS control architecture"),
            ("robot-vision", "Detección de agujeros con visión computacional", "Screw-hole detection using computer vision"),
            ("robot-pcb", "Diseño electrónico de la PCB del equipo", "Team PCB electronics design"),
        ],
        "sources": [("Código, URDF y simulación", "Code, URDF and simulation", GITHUB + "/4dof-pcb-screwing-manipulator/tree/main/ros2_ws"), ("Demostración experimental", "Experimental demonstration", "https://youtube.com/shorts/tFkdfhnoOUY?feature=share")],
    },
    "plc-hmi-pneumatic-hydraulic-automation": {
        "slug": "siemens-plc-hmi", "year": "2025", "area": ("Automatización industrial", "Industrial automation"),
        "intro": ("Programación y puesta en marcha de secuencias electroneumáticas y electrohidráulicas con PLC Siemens S7-1200, interfaz WinCC y bancos Festo de laboratorio.", "Programming and commissioning electropneumatic and electrohydraulic sequences using a Siemens S7-1200 PLC, WinCC interface and Festo laboratory training benches."),
        "challenge": ("Traducir requisitos de movimiento, temporización y supervisión de presión y velocidad a secuencias de PLC verificables. El trabajo se desarrolló durante el curso universitario de Sistemas Hidráulicos y Neumáticos, en colaboración con mi compañera de laboratorio.", "Translate motion, timing, pressure and speed supervision requirements into verifiable PLC sequences. The work was developed during the university Hydraulic and Pneumatic Systems course, in collaboration with my lab partner."),
        "contributions": [
            ("Implementé lógica Ladder mediante SET/RESET, temporizadores TON y contadores CTU, incluyendo secuencias de hasta ocho grupos.", "I implemented Ladder logic using SET/RESET, TON timers and CTU counters, including sequences of up to eight groups."),
            ("Programé normalización de señales de 0–10 V con NORM_X y escalamiento con SCALE_X para presión en bar y velocidad en RPM.", "I programmed 0–10 V signal normalization with NORM_X and scaling with SCALE_X for pressure in bar and speed in RPM."),
            ("Desarrollé junto a mi compañera una interfaz de dos pantallas KTP700 en WinCC, conectada por PROFINET al PLC, y validamos los circuitos en FluidSIM y bancos físicos.", "Together with my lab partner, I developed a two-screen KTP700 interface in WinCC connected to the PLC via PROFINET, and we validated circuits in FluidSIM and on physical training benches."),
        ],
        "steps": [
            (("Entradas", "Inputs"), ("Sensores 0–10 V · señales discretas · NORM_X/SCALE_X", "0–10 V sensors · discrete signals · NORM_X/SCALE_X")),
            (("Control", "Control"), ("S7-1200 · Ladder · SET/RESET · TON/CTU", "S7-1200 · Ladder · SET/RESET · TON/CTU")),
            (("Supervisión y proceso", "Supervision & process"), ("WinCC KTP700 · PROFINET · actuadores Festo", "WinCC KTP700 · PROFINET · Festo actuators")),
        ],
        "validation": ("Las secuencias y los circuitos se comprobaron en FluidSIM y se cablearon y pusieron en marcha en bancos de entrenamiento Festo. La evidencia de laboratorio incluye transiciones de la cascada de ocho grupos, señales escaladas, pantallas de supervisión y ensayos electropneumáticos y electrohidráulicos.", "The sequences and circuits were verified in FluidSIM, then wired and commissioned on Festo training benches. Laboratory evidence includes eight-group cascade transitions, scaled signals, supervision screens and electropneumatic and electrohydraulic tests."),
        "status": ("Se conservan redes Ladder, diagramas FluidSIM, capturas de HMI y fotografías de las pruebas. El proyecto editable original de TIA Portal está pendiente de recuperar. Las pruebas se realizaron en un contexto universitario.", "Ladder networks, FluidSIM diagrams, HMI screenshots and test photographs are documented. The original editable TIA Portal project remains to be recovered. Testing took place in a university setting."),
        "gallery": [
            ("plc-scaling", "Normalización y escalamiento analógico en TIA Portal", "Analog normalization and scaling in TIA Portal"),
            ("plc-sequence", "Transiciones Ladder de la cascada compleja", "Ladder transitions for the complex cascade"),
            ("plc-process", "Pantalla de supervisión y control de proceso WinCC", "WinCC process supervision and control screen"),
        ],
        "sources": [("Evidencias originales de laboratorio", "Original laboratory evidence", GITHUB + "/plc-hmi-pneumatic-hydraulic-automation/blob/main/docs/lab_evidence.md")],
    },
    "openmanipulator-x-intelligent-control": {
        "slug": "openmanipulator-control", "year": "2026", "area": ("Control inteligente", "Intelligent control"),
        "intro": ("Comparación de estrategias de control articular por corriente sobre un manipulador OpenMANIPULATOR-X con identificación experimental de la dinámica de sus cuatro juntas.", "Comparison of current-based joint-control strategies on an OpenMANIPULATOR-X manipulator, with experimental identification of its four joint dynamics."),
        "challenge": ("Evaluar el seguimiento articular ante dinámicas no lineales, acoplamiento entre juntas, gravedad y fricción. El equipo identificó la planta mediante modelos NARX y comparó seis controladores en simulación y hardware.", "Evaluate joint tracking under nonlinear dynamics, inter-joint coupling, gravity and friction. The team identified the plant using NARX models and compared six controllers in simulation and hardware."),
        "contributions": [
            ("Diseñé e implementé el controlador PI por corriente optimizado con algoritmo genético, utilizando una función de costo ITAE y de esfuerzo de control.", "I designed and implemented the genetic-algorithm-optimized current-based PI controller using an ITAE and control-effort cost function."),
            ("Propuse compensación de gravedad feedforward para reducir el error de estado estacionario asociado a la carga gravitacional.", "I proposed feedforward gravity compensation to reduce steady-state error associated with gravitational loading."),
            ("Participé en la identificación NARX, el benchmark en Simulink, las pruebas físicas a 100 Hz y la elaboración del artículo técnico del equipo.", "I contributed to NARX identification, Simulink benchmarking, 100 Hz hardware experiments and team technical-paper preparation."),
        ],
        "steps": [
            (("Identificación", "Identification"), ("Dynamixel X430 · corriente/posición · modelo NARX", "Dynamixel X430 · current/position · NARX model")),
            (("Diseño y simulación", "Design & simulation"), ("MATLAB/Simulink · GA-PI · benchmark de seis estrategias", "MATLAB/Simulink · GA-PI · six-strategy benchmark")),
            (("Pruebas físicas", "Hardware tests"), ("Lazo de 100 Hz · trayectorias articulares · RMSE", "100 Hz loop · joint trajectories · RMSE")),
        ],
        "validation": ("El GA-PI alcanzó 0,0459 rad de RMSE en simulación y 0,15 rad en la prueba física de escalones simultáneos multijunta. La identificación NARX obtuvo RMSE inferior a 0,02 rad en las cuatro juntas. La reejecución del modelo recuperado de la junta 4 obtuvo 0,04561 rad en 6.079 muestras alineadas, próxima al resultado de simulación publicado.", "GA-PI achieved 0.0459 rad RMSE in simulation and 0.15 rad in the physical simultaneous multi-joint step test. NARX identification achieved RMSE below 0.02 rad across all four joints. Re-execution of the recovered joint 4 model yielded 0.04561 rad over 6,079 aligned samples, close to the published simulation result."),
        "status": ("El repositorio conserva el artículo, modelos recuperados, registros, script de optimización del GA-PI para la junta 4 e instrucciones de reproducción. El código completo de los seis controladores y el entorno original de hardware aún están pendientes de recuperar.", "The repository contains the paper, recovered models and records, the joint 4 GA-PI optimization script and reproduction instructions. Complete source for all six controllers and the original hardware workspace remain to be recovered."),
        "gallery": [
            ("control-reproduction", "Resultado de la reejecución del modelo GA-PI de la junta 4", "Re-executed joint 4 GA-PI model tracking"),
            ("control-result", "Seguimiento articular del GA-PI en hardware", "GA-PI joint tracking on hardware"),
            ("control-benchmark", "Comparación de los controladores del estudio", "Controller comparison from the study"),
        ],
        "sources": [("Modelos MATLAB y reproducción", "MATLAB models and reproduction", GITHUB + "/openmanipulator-x-intelligent-control/tree/main/matlab"), ("Videos de resultados físicos", "Hardware result videos", GITHUB + "/openmanipulator-x-intelligent-control/tree/main/videos")],
    },
}


def render_case(project, case, language):
    es = language == "es"
    t = lambda pair: pair[0] if es else pair[1]
    tr = lambda a, b: a if es else b
    parent = "../../"
    root = "../../" if es else "../../../"
    path = f"projects/{case['slug']}/"
    canonical = SITE + ("" if es else "en/") + path
    spanish_url = SITE + path
    english_url = SITE + "en/" + path
    title = t(project["title"])
    repo = GITHUB + "/" + project["repo"]
    metrics = list(project["metrics"])
    if project["repo"] == "plc-hmi-pneumatic-hydraulic-automation":
        metrics.append(("2", "2", "Pantallas HMI", "HMI screens"))
    if project["repo"] == "openmanipulator-x-intelligent-control":
        metrics.append(("6", "6", "Controladores comparados", "Controllers compared"))
    metric_html = "".join(f"<div><strong>{escape(tr(m[0],m[1]))}</strong><span>{escape(tr(m[2],m[3]))}</span></div>" for m in metrics)
    contribution_list = "".join(f"<li>{escape(t(item))}</li>" for item in case["contributions"])
    steps = "".join(f'<article><h3>{escape(t(name))}</h3><p>{escape(t(detail))}</p></article>' for name, detail in case["steps"])
    gallery = "".join(f'<figure><a href="{root}assets/{image}.webp" target="_blank" rel="noopener noreferrer"><img src="{root}assets/{image}.webp" alt="{escape(tr(caption_es,caption_en))}" loading="lazy"></a><figcaption>{escape(tr(caption_es,caption_en))}</figcaption></figure>' for image, caption_es, caption_en in case["gallery"])
    related = "".join(f'<a href="{parent}projects/{other["slug"]}/">{escape(t(other["area"]))} <span aria-hidden="true">↗</span></a>' for other in CASE_STUDIES.values() if other["slug"] != case["slug"])
    sources = "".join(f'<a class="button secondary" href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(tr(label_es,label_en))} <span aria-hidden="true">↗</span></a>' for label_es,label_en,url in case["sources"])
    return f'''<!DOCTYPE html>
<html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} | Sergio Beltran Abalos</title><meta name="description" content="{escape(t(case['intro']))}"><meta name="theme-color" content="#f5f2ed"><meta property="og:title" content="{escape(title)} | Sergio Beltran Abalos"><meta property="og:description" content="{escape(t(case['intro']))}"><meta property="og:url" content="{canonical}"><meta property="og:type" content="article"><meta property="og:locale" content="{tr('es_PE','en_US')}"><meta property="og:image" content="{SITE}assets/share-{language}.jpg?v=4"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}assets/share-{language}.jpg?v=4"><link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="es" href="{spanish_url}"><link rel="alternate" hreflang="en" href="{english_url}"><link rel="icon" href="{root}assets/favicon.svg"><link rel="stylesheet" href="{root}styles.css"></head>
<body class="case-page"><a class="skip" href="#main">{tr('Saltar al contenido','Skip to content')}</a><header class="header"><div class="nav-inner"><a class="wordmark" href="{parent}"><span class="brand-symbol">SB</span><span>Sergio Beltran<small>{tr('Ingeniería Mecatrónica','Mechatronics Engineering')}</small></span></a><nav aria-label="{tr('Navegación principal','Main navigation')}"><a href="{parent}#proyectos">{tr('Proyectos','Projects')}</a><a href="{parent}#experiencia">{tr('Experiencia','Experience')}</a><a href="{parent}#formacion">{tr('Formación','Education')}</a><a href="{parent}#contacto">{tr('Contacto','Contact')}</a></nav><div class="languages" aria-label="{tr('Idioma','Language')}"><a href="{root}{path}" lang="es" {'aria-current="page"' if es else ''}>ES</a><a href="{root}en/{path}" lang="en" {'aria-current="page"' if not es else ''}>EN</a></div></div></header>
<main id="main" class="wrap case-main"><a class="back-link" href="{parent}#proyectos">← {tr('Todos los proyectos','All projects')}</a><section class="case-intro"><div><p class="eyebrow">{escape(t(case['area']))} · UTEC · {case['year']}</p><h1>{escape(title)}</h1><p class="case-lead">{escape(t(case['intro']))}</p><div class="case-actions"><a class="button primary" href="{repo}" target="_blank" rel="noopener noreferrer">{tr('Ver repositorio','View repository')} <span aria-hidden="true">↗</span></a>{sources}</div></div><figure class="case-hero-photo"><img src="{root}assets/{project['image']}.webp" alt="{escape(title)}" fetchpriority="high"><figcaption>{tr('Proyecto de equipo · Evidencia técnica','Team project · Technical evidence')}</figcaption></figure></section>
<div class="case-metrics" aria-label="{tr('Resultados destacados','Key results')}">{metric_html}</div>
<section class="case-split"><article><p class="eyebrow">{tr('Contexto','Context')}</p><h2>{tr('El reto','The challenge')}</h2><p>{escape(t(case['challenge']))}</p></article><article class="case-contribution"><p class="eyebrow">{tr('Contribución personal','Personal contribution')}</p><h2>{tr('Qué implementé','What I implemented')}</h2><ul>{contribution_list}</ul></article></section>
<section class="case-section"><p class="eyebrow">{tr('Implementación','Implementation')}</p><h2>{tr('Arquitectura del sistema','System architecture')}</h2><div class="case-flow">{steps}</div></section>
<section class="case-section" id="evidencias"><p class="eyebrow">{tr('Resultados y evidencias','Results & evidence')}</p><h2>{tr('Validación experimental','Experimental validation')}</h2><p class="case-paragraph">{escape(t(case['validation']))}</p><div class="case-gallery">{gallery}</div></section>
<section class="case-availability"><div><p class="eyebrow">{tr('Documentación técnica','Technical documentation')}</p><h2>{tr('Estado de reproducción','Reproducibility status')}</h2><p>{escape(t(case['status']))}</p></div><a class="button primary" href="{repo}" target="_blank" rel="noopener noreferrer">{tr('Abrir documentación','Open documentation')} ↗</a></section>
<section class="case-related"><h2>{tr('Otros casos de estudio','Other case studies')}</h2><div>{related}</div></section></main><footer class="footer case-footer"><div class="wrap"><span>© 2026 Sergio Beltran Abalos</span><a href="{parent}#contacto">{tr('CV y contacto','CV & contact')} ↗</a></div></footer></body></html>'''

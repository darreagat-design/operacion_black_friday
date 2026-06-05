from pathlib import Path

try:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_ALIGN_VERTICAL
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Pt, RGBColor
except ModuleNotFoundError as error:
    raise SystemExit(
        "Falta instalar python-docx. Ejecuta: pip install python-docx"
    ) from error


ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
OUTPUT_PATH = DOCS_DIR / "Documento_Tecnico_Operacion_Black_Friday.docx"


RESULT_ROWS = [
    [
        "Carga baja",
        "50",
        "2 min",
        "503.39 ms",
        "4.24 s",
        "7.63%",
        "43.83 req/s",
        "El sistema respondió correctamente. Los errores corresponden al endpoint /api/random-error, que falla de forma controlada.",
    ],
    [
        "Carga media",
        "100",
        "5 min",
        "554.57 ms",
        "4.27 s",
        "8.33%",
        "89.39 req/s",
        "El sistema mantuvo estabilidad con mayor concurrencia.",
    ],
    [
        "Carga alta",
        "200",
        "10 min",
        "635.53 ms",
        "4.39 s",
        "8.53%",
        "171.13 req/s",
        "El sistema soportó la carga alta sin fallos críticos.",
    ],
    [
        "Soak test",
        "50",
        "20 min",
        "476.12 ms",
        "4.33 s",
        "7.85%",
        "47.92 req/s",
        "El sistema se mantuvo disponible durante carga sostenida.",
    ],
]

EVIDENCE_IMAGES = [
    ("scenario_low_terminal.png", "Figura 1. Resultado en terminal del escenario de carga baja."),
    ("scenario_low_terminal2.png", "Figura 2. Detalle adicional del escenario de carga baja."),
    ("scenario_low_grafana.png", "Figura 3. Dashboard de Grafana durante la carga baja."),
    ("scenario_medium_terminal.png", "Figura 4. Resultado en terminal del escenario de carga media."),
    ("scenario_medium_terminal2.png", "Figura 5. Detalle adicional del escenario de carga media."),
    ("scenario_medium_grafana.png", "Figura 6. Dashboard de Grafana durante la carga media."),
    ("scenario_high_terminal.png", "Figura 7. Resultado en terminal del escenario de carga alta."),
    ("scenario_high_terminal2.png", "Figura 8. Detalle adicional del escenario de carga alta."),
    ("scenario_high_grafana.png", "Figura 9. Dashboard de Grafana durante la carga alta."),
    ("soak-test-terminal.png", "Figura 10. Resultado en terminal del soak test."),
    ("soak-test-grafana.png", "Figura 11. Dashboard de Grafana durante el soak test."),
]


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin_name, value in {
        "top": top,
        "start": start,
        "bottom": bottom,
        "end": end,
    }.items():
        node = tc_mar.find(qn(f"w:{margin_name}"))
        if node is None:
            node = OxmlElement(f"w:{margin_name}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_width(table, widths):
    for row in table.rows:
        for idx, width in enumerate(widths):
            if idx < len(row.cells):
                row.cells[idx].width = Inches(width)


def style_table(table, header_fill="F2F4F7"):
    table.style = "Table Grid"
    table.autofit = False
    for row_idx, row in enumerate(table.rows):
        for cell in row.cells:
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell)
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(2)
                for run in paragraph.runs:
                    run.font.name = "Calibri"
                    run.font.size = Pt(9)
            if row_idx == 0:
                set_cell_shading(cell, header_fill)
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.bold = True


def add_heading(doc, text, level=1):
    heading = doc.add_heading(text, level=level)
    for run in heading.runs:
        run.font.name = "Calibri"
        run.font.color.rgb = RGBColor(46, 116, 181 if level < 3 else 120)
    return heading


def add_bullets(doc, items):
    for item in items:
        paragraph = doc.add_paragraph(style="List Bullet")
        paragraph.add_run(item)


def add_commands(doc, commands):
    for command in commands:
        paragraph = doc.add_paragraph(style="List Bullet")
        run = paragraph.add_run(command)
        run.font.name = "Consolas"


def add_caption(doc, text):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(8)
    run = paragraph.add_run(text)
    run.italic = True
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(89, 89, 89)


def add_results_table(doc):
    headers = [
        "Escenario",
        "Usuarios",
        "Duración",
        "Latencia promedio",
        "P95",
        "Error rate",
        "Throughput",
        "Observaciones",
    ]
    table = doc.add_table(rows=1, cols=len(headers))
    for idx, header in enumerate(headers):
        table.rows[0].cells[idx].text = header
    for row_data in RESULT_ROWS:
        row = table.add_row()
        for idx, value in enumerate(row_data):
            row.cells[idx].text = value
    style_table(table, header_fill="E8EEF5")
    set_table_width(table, [0.8, 0.6, 0.7, 0.9, 0.55, 0.65, 0.85, 2.4])


def add_endpoint_table(doc):
    rows = [
        ["/api/health", "Disponibilidad", "Endpoint normal que responde HTTP 200 rapidamente."],
        ["/api/slow", "Latencia artificial", "Espera entre 3 y 5 segundos antes de responder HTTP 200."],
        ["/api/random-error", "Errores controlados", "Responde HTTP 200 o HTTP 500 segun una probabilidad aleatoria."],
        ["/api/memory", "Consumo de memoria", "Retiene bloques en memoria para simular crecimiento progresivo."],
        ["/api/memory/reset", "Reinicio de memoria", "Limpia los bloques retenidos para reiniciar la prueba."],
        ["/metrics", "Observabilidad", "Expone metricas compatibles con Prometheus."],
    ]
    table = doc.add_table(rows=1, cols=3)
    for idx, header in enumerate(["Endpoint", "Proposito", "Comportamiento esperado"]):
        table.rows[0].cells[idx].text = header
    for row_data in rows:
        row = table.add_row()
        for idx, value in enumerate(row_data):
            row.cells[idx].text = value
    style_table(table, header_fill="E8EEF5")
    set_table_width(table, [1.6, 1.6, 3.3])


def configure_styles(doc):
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.1

    for style_name, size, color in [
        ("Heading 1", 16, RGBColor(46, 116, 181)),
        ("Heading 2", 13, RGBColor(46, 116, 181)),
        ("Heading 3", 12, RGBColor(31, 77, 120)),
    ]:
        style = styles[style_name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.color.rgb = color
        style.paragraph_format.space_before = Pt(12)
        style.paragraph_format.space_after = Pt(6)


def build_document():
    doc = Document()
    configure_styles(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_before = Pt(90)
    title_run = title.add_run("Operación Black Friday")
    title_run.bold = True
    title_run.font.size = Pt(24)
    title_run.font.color.rgb = RGBColor(31, 77, 120)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.add_run(
        "Evaluación de observabilidad y rendimiento de una plataforma de comercio electrónico"
    ).font.size = Pt(13)

    metadata = [
        "Universidad Mariano Gálvez de Guatemala",
        "Curso: Ingeniería de Software",
        "Estudiante: Yojeved Arreaga",
        "Fecha: 2026",
    ]
    for item in metadata:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(item).font.size = Pt(12)

    doc.add_page_break()

    add_heading(doc, "Índice", 1)
    index_items = [
        "1. Introducción",
        "2. Objetivos",
        "3. Descripción de la arquitectura",
        "4. Diseño de endpoints",
        "5. Configuración de observabilidad",
        "6. Pruebas de carga con k6",
        "7. Resultados y evidencias",
        "8. Análisis de bottlenecks",
        "9. Propuesta de optimización",
        "10. Conclusiones y lecciones aprendidas",
        "11. Anexo: comandos principales",
    ]
    add_bullets(doc, index_items)
    doc.add_page_break()

    add_heading(doc, "1. Introducción", 1)
    doc.add_paragraph(
        "Durante eventos de alto tráfico como Black Friday, una plataforma de comercio electrónico puede experimentar lentitud, caídas, errores intermitentes y consumo excesivo de memoria. Este proyecto construye una API simulada para evaluar esos riesgos mediante métricas, dashboards y pruebas de carga reproducibles."
    )

    add_heading(doc, "2. Objetivos", 1)
    add_heading(doc, "Objetivo general", 2)
    doc.add_paragraph(
        "Evaluar mediante observabilidad y pruebas de carga si una API simulada está preparada para soportar carga masiva."
    )
    add_heading(doc, "Objetivos específicos", 2)
    add_bullets(
        doc,
        [
            "Construir un entorno Docker con API, Prometheus y Grafana.",
            "Exponer métricas técnicas del backend.",
            "Ejecutar escenarios de carga con k6.",
            "Analizar latencia, errores, throughput, CPU, memoria y event loop.",
            "Proponer mejoras técnicas basadas en evidencias.",
        ],
    )

    add_heading(doc, "3. Descripción de la arquitectura", 1)
    doc.add_paragraph(
        "La solución se compone de un backend Express que expone endpoints simulados, un endpoint /metrics generado con prom-client, Prometheus como recolector de métricas, Grafana como capa de visualización, k6 como herramienta de carga y Docker Compose como orquestador local."
    )
    add_bullets(
        doc,
        [
            "Backend Express: servicio principal de la API.",
            "Endpoints simulados: representan salud, lentitud, errores y consumo de memoria.",
            "/metrics: expone métricas default de Node.js y métricas HTTP personalizadas.",
            "Prometheus: consulta periódicamente las métricas del backend.",
            "Grafana: muestra paneles de disponibilidad, CPU, memoria, event loop y requests.",
            "k6: genera carga baja, media, alta y sostenida.",
            "Docker Compose: ejecuta los servicios en contenedores conectados.",
        ],
    )

    add_heading(doc, "4. Diagrama de arquitectura", 1)
    doc.add_paragraph("El diagrama Mermaid editable se encuentra en README.md.")
    diagram = (
        "Usuario / Navegador\n"
        "|\n"
        "v\n"
        "Backend Node.js + Express <----- k6\n"
        "|\n"
        "v\n"
        "/metrics\n"
        "|\n"
        "v\n"
        "Prometheus\n"
        "|\n"
        "v\n"
        "Grafana"
    )
    block = doc.add_paragraph()
    block.paragraph_format.left_indent = Inches(0.35)
    block.paragraph_format.space_before = Pt(6)
    run = block.add_run(diagram)
    run.font.name = "Consolas"
    run.font.size = Pt(10)

    add_heading(doc, "5. Diseño de endpoints", 1)
    add_endpoint_table(doc)

    add_heading(doc, "6. Configuración de observabilidad", 1)
    doc.add_paragraph(
        "El backend usa prom-client para exponer métricas default de Node.js y métricas personalizadas de tráfico HTTP. Prometheus recolecta estas métricas y Grafana las presenta en un dashboard operativo."
    )
    add_bullets(
        doc,
        [
            "up: indica si Prometheus puede alcanzar el backend.",
            "process_cpu_user_seconds_total: tiempo de CPU de usuario consumido por el proceso.",
            "process_resident_memory_bytes: memoria RAM residente usada por el proceso.",
            "nodejs_eventloop_lag_seconds: retraso del event loop de Node.js.",
            "http_requests_total: total de solicitudes por método, ruta y código de estado.",
            "http_request_duration_seconds: duración de solicitudes HTTP en segundos.",
        ],
    )

    add_heading(doc, "7. Pruebas de carga con k6", 1)
    doc.add_paragraph(
        "Los scripts de k6 ejecutan tráfico realista contra los endpoints de la API. Cada escenario valida disponibilidad, latencia, errores controlados y retención de memoria con thresholds razonables para evitar fallos artificiales."
    )
    add_bullets(
        doc,
        [
            "scenario-low.js: 50 usuarios durante 2 minutos.",
            "scenario-medium.js: 100 usuarios durante 5 minutos.",
            "scenario-high.js: 200 usuarios durante 10 minutos.",
            "soak-test.js: 50 usuarios durante 20 minutos para detectar degradación progresiva.",
        ],
    )

    add_heading(doc, "8. Resultados tabulados", 1)
    add_results_table(doc)

    add_heading(doc, "9. Evidencias gráficas", 1)
    for image_name, caption in EVIDENCE_IMAGES:
        image_path = DOCS_DIR / image_name
        if not image_path.exists():
            continue
        doc.add_paragraph(caption)
        doc.add_picture(str(image_path), width=Inches(6))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_caption(doc, caption)

    add_heading(doc, "10. Análisis de bottlenecks identificados", 1)
    add_bullets(
        doc,
        [
            "CPU: tuvo picos durante carga media y alta, pero sin saturación crítica.",
            "RAM: aumentó por el endpoint /api/memory, mostrando retención controlada.",
            "Event loop: presentó picos por carga concurrente y endpoint lento, pero no provocó caída.",
            "Aplicación: /api/slow impactó directamente la latencia.",
            "Errores: /api/random-error generó errores esperados y controlados.",
        ],
    )

    add_heading(doc, "11. Análisis del soak test", 1)
    soak_answers = [
        ("¿La latencia aumentó con el tiempo?", "Se mantuvo relativamente estable. Los valores cercanos a 4 segundos se explican por /api/slow, sin degradación progresiva grave."),
        ("¿La memoria regresó a su estado inicial?", "No regresó completamente al estado inicial; quedó por encima del valor inicial, indicando retención parcial de memoria."),
        ("¿Existe indicio de fuga de memoria?", "Sí, existe un indicio controlado de fuga simulada provocado por /api/memory."),
        ("¿Qué endpoint generó más impacto?", "/api/slow generó mayor impacto en latencia y /api/memory generó mayor impacto en RAM."),
    ]
    for question, answer in soak_answers:
        p = doc.add_paragraph()
        p.add_run(question).bold = True
        doc.add_paragraph(answer)

    add_heading(doc, "12. Propuesta de optimización", 1)
    add_bullets(
        doc,
        [
            "Implementar Redis para cachear respuestas frecuentes.",
            "Usar balanceador de carga para distribuir tráfico entre varias instancias del backend.",
            "Refactorizar endpoints lentos y liberar memoria correctamente.",
            "Agregar auto scaling basado en CPU, RAM o latencia.",
            "Mejorar control de errores y circuit breakers para servicios inestables.",
        ],
    )

    add_heading(doc, "13. Conclusiones técnicas", 1)
    add_bullets(
        doc,
        [
            "El entorno Docker permitió reproducibilidad.",
            "Prometheus y Grafana permitieron observar métricas reales.",
            "k6 permitió simular carga progresiva y sostenida.",
            "El sistema soportó las pruebas sin caída.",
            "Los puntos críticos fueron latencia artificial y retención de memoria.",
            "Las mejoras propuestas permitirían preparar el sistema para escenarios reales de Black Friday.",
        ],
    )

    add_heading(doc, "14. Lecciones aprendidas", 1)
    add_bullets(
        doc,
        [
            "Importancia de medir antes de optimizar.",
            "Valor del P95 para representar mejor la experiencia real del usuario.",
            "Diferencia entre error controlado y caida real.",
            "Importancia de observabilidad en produccion.",
        ],
    )

    add_heading(doc, "15. Anexo: comandos principales", 1)
    add_commands(
        doc,
        [
            "docker compose up --build",
            "docker compose down",
            "k6 run k6/scenario-low.js",
            "k6 run k6/scenario-medium.js",
            "k6 run k6/scenario-high.js",
            "k6 run k6/soak-test.js",
        ],
    )

    return doc


def main():
    DOCS_DIR.mkdir(exist_ok=True)
    document = build_document()
    document.save(OUTPUT_PATH)
    print(f"Documento generado: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

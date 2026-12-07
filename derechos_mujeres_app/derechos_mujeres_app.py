import reflex as rx

# Base de datos de los 15 Derechos de la Cartilla Oficial de México
DERECHOS_LISTA = [
    {
        "num": "01",
        "titulo": "Derecho a ser libre y ser feliz",
        "desc": "Autonomía e independencia para tomar decisiones sobre el propio plan de vida sin coerción ni subordinación.",
        "categoria": "Autonomía",
        "img": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "02",
        "titulo": "Derecho a vivir en familia y en paz",
        "desc": "Garantía de entornos familiares armónicos, afectivos, respetuosos y libres de violencia o cualquier tipo de abuso.",
        "categoria": "Familia",
        "img": "https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "03",
        "titulo": "Derecho a la educación",
        "desc": "Acceso libre a educación laica, gratuita, inclusiva y libre de sesgos o estereotipos de género.",
        "categoria": "Desarrollo",
        "img": "https://images.unsplash.com/photo-1523240795612-9a054b0db644?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "04",
        "titulo": "Derecho a la salud integral",
        "desc": "Atención médica oportuna, de calidad, con enfoque de género y pleno acceso a derechos sexuales y reproductivos.",
        "categoria": "Salud",
        "img": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "05",
        "titulo": "Derecho a la vivienda adecuada",
        "desc": "Espacio seguro, insumos básicos y certeza jurídica sobre la propiedad y la tenencia de la tierra.",
        "categoria": "Bienestar",
        "img": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "06",
        "titulo": "Derechos comunitarios",
        "desc": "Participación activa e igualitaria en asambleas, toma de decisiones locales y preservación cultural.",
        "categoria": "Comunidad",
        "img": "https://images.unsplash.com/photo-1529156069898-49953e39b3ac?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "07",
        "titulo": "Derecho a la identidad",
        "desc": "Reconocimiento oficial, documentos de identidad y pleno derecho a decidir libremente sobre la vida propia.",
        "categoria": "Identidad",
        "img": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "08",
        "titulo": "Derecho a la cultura",
        "desc": "Libre acceso y creación en expresiones artísticas, tradiciones y patrimonio cultural sin discriminación.",
        "categoria": "Desarrollo",
        "img": "https://images.unsplash.com/photo-1460661419201-fd4cecdf8a8b?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "09",
        "titulo": "Libre expresión y tránsito",
        "desc": "Libertad para manifestarse, opinar y desplazarse por el territorio nacional en entornos públicos seguros.",
        "categoria": "Libertades",
        "img": "https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "10",
        "titulo": "Acceso a la justicia",
        "desc": "Garantía de debido proceso, atención especializada con perspectiva de género y cero impunidad.",
        "categoria": "Justicia",
        "img": "https://images.unsplash.com/photo-1589829545856-d10d557cf95f?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "11",
        "titulo": "Participación política",
        "desc": "Derecho a votar y ser electa en condiciones de paridad total en todos los niveles de gobierno.",
        "categoria": "Política",
        "img": "https://images.unsplash.com/photo-1573497019940-1c28c88b4f3e?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "12",
        "titulo": "Derechos digitales",
        "desc": "Navegación segura, protección de datos personales y erradicación del ciberacoso y violencia digital.",
        "categoria": "Digital",
        "img": "https://images.unsplash.com/photo-1531482615713-2afd69097998?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "13",
        "titulo": "Protección a Niñas y Adolescentes",
        "desc": "Prioridad en su desarrollo integral, protección total contra el trabajo infantil, abuso y violencia.",
        "categoria": "Protección",
        "img": "https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "14",
        "titulo": "Trabajo digno y salario igual",
        "desc": "Igualdad de remuneración por trabajo de igual valor, sin acoso ni discriminación laboral.",
        "categoria": "Trabajo",
        "img": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=600&q=80",
    },
    {
        "num": "15",
        "titulo": "Vida libre de violencias",
        "desc": "Erradicación absoluta de la violencia física, psicológica, económica, patrimonial y feminicida.",
        "categoria": "Seguridad",
        "img": "https://images.unsplash.com/photo-1509099836639-18ba1795216d?auto=format&fit=crop&w=600&q=80",
    },
]

FUENTES_OFICIALES = [
    {
        "titulo": "Cartilla de Derechos de las Mujeres (PDF)",
        "fuente": "Gobierno de México / Inmujeres",
        "url": "https://cartilladelosderechos.mujeres.gob.mx/pdf/Cartilla_de_Derechos_de_las_Mujeres.pdf",
    },
    {
        "titulo": "Portal Oficial Cartilla de Derechos",
        "fuente": "Secretaría de las Mujeres",
        "url": "https://cartilladelosderechos.mujeres.gob.mx/",
    },
    {
        "titulo": "Niñas y Adolescentes: Vida Libre de Violencia",
        "fuente": "REDIM",
        "url": "https://investigaciones.derechosinfancia.org.mx/ninas-y-adolescentes-tienen-derecho-a-vivir-una-vida-libre-de-violencias-y-con-oportunidades/",
    },
    {
        "titulo": "Materiales Pedagógicos Punto Género",
        "fuente": "Inmujeres",
        "url": "https://puntogenero.mujeres.gob.mx/materiales.html",
    },
    {
        "titulo": "Derechos de las Mujeres e Igualdad",
        "fuente": "Amnistía Internacional",
        "url": "https://www.es.amnesty.org/en-que-estamos/temas/derechos-de-las-mujeres/",
    },
    {
        "titulo": "ODS 5: Igualdad de Género",
        "fuente": "Organización de las Naciones Unidas (ONU)",
        "url": "https://www.un.org/sustainabledevelopment/es/gender-equality/",
    },
]


def navbar() -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.hstack(
                rx.icon("scale", size=26, color="#e9d5ff"),
                rx.heading("DerechosMujeres.mx", size="5", color="white", font_weight="bold"),
                align="center",
                spacing="2",
            ),
            rx.spacer(),
            rx.hstack(
                rx.link("Inicio", href="#hero", color="white", font_weight="bold"),
                rx.link("15 Derechos", href="#derechos", color="white", font_weight="bold"),
                rx.link("ONU ODS 5", href="#ods5", color="white", font_weight="bold"),
                rx.link("Fuentes", href="#fuentes", color="white", font_weight="bold"),
                spacing="6",
            ),
            align="center",
            max_width="1200px",
            margin_x="auto",
            padding_x="6",
            padding_y="4",
        ),
        background="linear-gradient(90deg, #4c1d95 0%, #6b21a8 100%)",
        position="sticky",
        top="0",
        z_index="1000",
        shadow="xl",
    )


def hero_section() -> rx.Component:
    return rx.box(
        rx.grid(
            rx.vstack(
                rx.badge("Plataforma Informativa Oficial", color_scheme="purple", variant="solid", size="3"),
                rx.heading(
                    "Derechos de las Mujeres en México",
                    size="9",
                    color="white",
                    font_weight="extrabold",
                    class_name="leading-tight mt-2",
                ),
                rx.text(
                    "Compendio informativo basado en la Cartilla de Derechos de las Mujeres, Inmujeres, Amnistía Internacional y la ONU. Conoce, exige y ejerce tu autonomía y seguridad.",
                    size="4",
                    color="#f3e8ff",
                    class_name="mt-3 leading-relaxed",
                ),
                rx.hstack(
                    rx.link(
                        rx.button(
                            rx.icon("download", size=18),
                            "Descargar Cartilla (PDF)",
                            size="3",
                            color_scheme="pink",
                            variant="solid",
                            cursor="pointer",
                        ),
                        href="https://cartilladelosderechos.mujeres.gob.mx/pdf/Cartilla_de_Derechos_de_las_Mujeres.pdf",
                        is_external=True,
                    ),
                    rx.link(
                        rx.button(
                            "Ver los 15 Derechos",
                            size="3",
                            color_scheme="purple",
                            variant="surface",
                            cursor="pointer",
                        ),
                        href="#derechos",
                    ),
                    spacing="4",
                    class_name="mt-6",
                ),
                align="start",
                justify="center",
                spacing="3",
            ),
            rx.box(
                rx.image(
                    src="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=800&q=80",
                    alt="Mujeres mexicanas profesional y empoderada",
                    border_radius="2xl",
                    shadow="2xl",
                    width="100%",
                    max_height="400px",
                    object_fit="cover",
                    class_name="border-4 border-purple-400/30",
                ),
                class_name="p-2",
            ),
            columns=rx.breakpoints(initial="1", md="2"),
            spacing="8",
            max_width="1200px",
            margin_x="auto",
            padding_x="6",
            padding_y="16",
            align="center",
        ),
        id="hero",
        background="linear-gradient(135deg, #2e1065 0%, #581c87 50%, #701a75 100%)",
    )


def tarjeta_derecho(item: dict) -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.box(
                rx.image(
                    src=item["img"],
                    alt=item["titulo"],
                    height="160px",
                    width="100%",
                    object_fit="cover",
                    border_radius="md",
                ),
                width="100%",
                class_name="mb-3",
            ),
            rx.hstack(
                rx.badge(item["num"], color_scheme="purple", variant="solid", size="3"),
                rx.badge(item["categoria"], color_scheme="pink", variant="soft", size="2"),
                align="center",
                width="100%",
            ),
            rx.heading(item["titulo"], size="4", color="#0f172a", font_weight="bold", class_name="mt-1"),
            rx.text(item["desc"], size="2", color="#334155", class_name="leading-relaxed mt-1"),
            spacing="2",
            align="start",
        ),
        size="3",
        variant="classic",
        class_name="hover:shadow-2xl transition-all duration-300 transform hover:-translate-y-1 bg-white border border-purple-100",
    )


def derechos_grid() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.heading("Los 15 Derechos Fundamentales de la Cartilla", size="8", align="center", color="#1e1b4b", font_weight="extrabold"),
            rx.text(
                "Instrumento pedagógico para el empoderamiento y garantía de la igualdad sustantiva en México.",
                size="4",
                align="center",
                color="#475569",
                class_name="mb-10 max-w-2xl",
            ),
            rx.grid(
                *[tarjeta_derecho(item) for item in DERECHOS_LISTA],
                columns=rx.breakpoints(initial="1", sm="2", lg="3"),
                spacing="6",
                width="100%",
            ),
            max_width="1200px",
            margin_x="auto",
            padding_x="6",
            padding_y="16",
            align="center",
        ),
        id="derechos",
        background="#f8fafc",
    )


def ods5_section() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon("globe", size=28, color="#b45309"),
                rx.badge("Marco Internacional ONU", color_scheme="amber", size="2"),
                align="center",
                spacing="2",
            ),
            rx.heading("Objetivo de Desarrollo Sostenible 5: Igualdad de Género", size="8", align="center", color="#78350f", font_weight="bold"),
            rx.text(
                "La igualdad de género no solo es un derecho humano fundamental, sino la base necesaria para conseguir un mundo próspero, sostenible y en paz.",
                size="4",
                color="#451a03",
                align="center",
                class_name="max-w-3xl leading-relaxed mt-2 font-medium",
            ),
            rx.grid(
                rx.card(
                    rx.vstack(
                        rx.icon("shield-alert", size=32, color="#be123c"),
                        rx.heading("Erradicar la Violencia", size="4", color="#881337"),
                        rx.text("Eliminar todas las formas de violencia contra mujeres y niñas en los ámbitos público y privado.", size="2", color="#4c0519"),
                    ),
                    class_name="bg-white p-4 shadow-sm border border-rose-200",
                ),
                rx.card(
                    rx.vstack(
                        rx.icon("briefcase", size=32, color="#1d4ed8"),
                        rx.heading("Valoración del Trabajo", size="4", color="#1e40af"),
                        rx.text("Reconocer y valorar el trabajo de cuidados y doméstico no remunerado.", size="2", color="#1e3a8a"),
                    ),
                    class_name="bg-white p-4 shadow-sm border border-blue-200",
                ),
                rx.card(
                    rx.vstack(
                        rx.icon("users", size=32, color="#15803d"),
                        rx.heading("Liderazgo Paritario", size="4", color="#166534"),
                        rx.text("Asegurar la participación plena y efectiva de las mujeres en la toma de decisiones.", size="2", color="#14532d"),
                    ),
                    class_name="bg-white p-4 shadow-sm border border-green-200",
                ),
                columns=rx.breakpoints(initial="1", sm="3"),
                spacing="6",
                class_name="mt-8 w-full max-w-5xl",
            ),
            max_width="1200px",
            margin_x="auto",
            padding_x="6",
            padding_y="16",
            align="center",
        ),
        id="ods5",
        background="#fffbeb",
    )


def fuentes_section() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.heading("Enlaces y Documentación Consultada", size="7", align="center", color="#0f172a", font_weight="bold"),
            rx.text("Información verificada extraída de las siguientes fuentes oficiales:", size="3", color="#475569", class_name="mb-6"),
            rx.vstack(
                *[
                    rx.hstack(
                        rx.icon("link-2", size=22, color="#7e22ce"),
                        rx.vstack(
                            rx.link(fuente["titulo"], href=fuente["url"], is_external=True, font_weight="bold", color="#581c87", size="3", class_name="hover:underline"),
                            rx.text(fuente["fuente"], size="2", color="#64748b"),
                            spacing="0",
                            align="start",
                        ),
                        align="center",
                        spacing="3",
                        class_name="p-4 bg-white rounded-xl shadow-md border border-purple-100 w-full hover:border-purple-400 transition-all",
                    )
                    for fuente in FUENTES_OFICIALES
                ],
                spacing="3",
                width="100%",
                max_width="750px",
            ),
            max_width="1200px",
            margin_x="auto",
            padding_x="6",
            padding_y="16",
            align="center",
        ),
        id="fuentes",
        background="#ffffff",
    )


def footer() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text("Plataforma informativa construida con Reflex (Python Pure Framework).", size="2", color="#cbd5e1"),
            rx.text("Información pública bajo principios de transparencia e igualdad sustantiva.", size="1", color="#94a3b8"),
            align="center",
            spacing="1",
            padding_y="8",
        ),
        background="#0f172a",
        width="100%",
    )


def index() -> rx.Component:
    return rx.box(
        navbar(),
        hero_section(),
        derechos_grid(),
        ods5_section(),
        fuentes_section(),
        footer(),
        font_family="system-ui, sans-serif",
    )


app = rx.App()
app.add_page(index, title="Derechos de las Mujeres en México | Guía Oficial")
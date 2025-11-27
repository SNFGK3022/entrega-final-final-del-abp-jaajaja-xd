import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "Línea del Tiempo Interactiva"
    page.padding = 20
    page.scroll = "auto"
    
    eventos = [
        {
            "año": "1971",
            "titulo": "Intel 4004",
            "descripcion": "El primer microprocesador comercial, desarrollado para una calculadora japonesa. Tenía 4 bits de arquitectura y 2.300 transistores.",
            "color": ft.Colors.DEEP_PURPLE,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/Intel_4004.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_del_procesador_Intel_4004_y_sus_creadores_Federico_Faggin_Ted_Huff_y_Stanley_Mazori__11-19%2018_17.mp4"
        },
        {
            "año": "1972",
            "titulo": "Intel 8008",
            "descripcion": "Diseñado por Ted Hoff y Stan Mazor; fue una evolución temprana hacia los microprocesadores de propósito general.",
            "color": ft.Colors.BLUE,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/intel_8008.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_del_Microprocesador_Entel_8008_Creado_en_1972__11-19%2018_39.mp4"
        },
        {
            "año": "1974",
            "titulo": "Intel 8080",
            "descripcion": "Creado principalmente por Federico Faggin; se considera el primer microprocesador verdaderamente utilizable que impulsó la era de la computación personal.",
            "color": ft.Colors.CYAN,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/intel_8080.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_y_dise%C3%B1o_del_procesador_Intel_8080__11-19%2019_27.mp4"
        },
        {
            "año": "1978-1979",
            "titulo": "Intel 8086 / 8088",
            "descripcion": "Procesadores que iniciaron la arquitectura x86; el 8088 fue el elegido para el IBM PC.",
            "color": ft.Colors.INDIGO,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/intel_8086.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Procesadores_ENTEL_8086_y_8088_historia_y_caracteristicas__11-19%2019_27.mp4"
        },
        {
            "año": "1982",
            "titulo": "Intel 80286",
            "descripcion": "Procesador de 16 bits que introdujo modos protegidos y amplió capacidades para sistemas operativos más avanzados.",
            "color": ft.Colors.LIME,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/intel_80286.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_y_Caracteristicas_del_Microprocesador_Intel_800286_de_1982__11-19%2019_28%20(1).mp4"
        },
        {
            "año": "1985",
            "titulo": "Intel 80386",
            "descripcion": "Procesador de 32 bits que permitió sistemas operativos multitarea más completos y compatibilidad con aplicaciones avanzadas.",
            "color": ft.Colors.TEAL,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/Intel_80386.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_y_Caracteristicas_del_Microprocesador_ENTEL_80386_de_1985__11-20%2016_38.mp4"
        },
        {
            "año": "1993",
            "titulo": "Intel Pentium",
            "descripcion": "Línea de CPU de gama media que equilibró rendimiento y asequibilidad; transformó la marca Pentium en un referente en PCs.",
            "color": ft.Colors.AMBER,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/1993_%20intel%20pentium.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_y_Caracteristicas_del_Procesador_Intel_Pentium_1993__11-20%2016_38%20(1).mp4"
        },
        {
            "año": "1996",
            "titulo": "AMD K5",
            "descripcion": "Primer procesador x86 totalmente original de AMD, diseñado para competir con los Pentium de Intel.",
            "color": ft.Colors.PINK,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/AMD-K5.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_y_Caracteristicas_del_Procesador_AMD_K5_de_1995__11-20%2016_01.mp4"
        },
        {
            "año": "1997",
            "titulo": "Intel Pentium II",
            "descripcion": "Familia de procesadores basada en la arquitectura P6, utilizada en equipos de escritorio y servidores ligeros.",
            "color": ft.Colors.BROWN,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/1997%20%20intel%20pentium%202.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_y_Caracteristicas_del_Intel_Pentium_II_de_1997__11-20%2016_11.mp4"
        },
        {
            "año": "1999",
            "titulo": "AMD Athlon",
            "descripcion": "Procesador que competía directamente con las ofertas de Intel en rendimiento por ciclo y marcó el resurgir de AMD en el mercado de consumo.",
            "color": ft.Colors.LIGHT_BLUE,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/1999%20%20AMD%20athlon.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_y_Caracteristicas_del_Microprocesador_AMD_Athlon_1999__11-19%2019_01.mp4"
        },
        {
            "año": "2003",
            "titulo": "AMD Opteron",
            "descripcion": "Línea de procesadores para servidores y estaciones de trabajo basada en la arquitectura x86-64 (AMD64).",
            "color": ft.Colors.GREEN_700,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/2003-AMD%20%20Opteron.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Historia_y_Caracteristicas_de_los_Procesadores_AMD_Opteron__11-19%2019_01.mp4"
        },
        {
            "año": "2006",
            "titulo": "Intel Core 2 Duo",
            "descripcion": "Familia de procesadores de doble núcleo que mejoró eficiencia y rendimiento frente a generaciones anteriores.",
            "color": ft.Colors.BLUE_GREY,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/2006-%20intel%20core%202%20duo.webp",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Intel_Core_2_Duo_Procesador_Doble_Nucleo_Lanzamiento_2006__11-19%2019_01.mp4"
        },
        {
            "año": "2011",
            "titulo": "Intel Core i5",
            "descripcion": "Procesadores de rango medio versátiles, pensados para usuarios que requieren buen rendimiento en tareas diarias y gaming ligero.",
            "color": ft.Colors.INDIGO,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/2011-intel%20core%205.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Linea_de_procesadores_Intel_Core_i5_historia_y_caracteristicas__11-19%2019_01.mp4"
        },
        {
            "año": "2012",
            "titulo": "Intel Core i7",
            "descripcion": "Familia de procesadores de alto rendimiento para multitarea y aplicaciones exigentes.",
            "color": ft.Colors.PURPLE,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/2012-intel%20core%207.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Intel_Core_i7_Microprocesador_Tecnologia_Intel_2012__11-19%2019_02.mp4"
        },
        {
            "año": "2017",
            "titulo": "Intel Core i9",
            "descripcion": "Línea de procesadores de gama alta para entusiastas y profesionales, con más núcleos y mayor rendimiento.",
            "color": ft.Colors.RED,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/intel%20core%209.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Procesador_Intel_Core_i9_Caracteristicas_y_Historia__11-20%2016_41.mp4"
        },
        {
            "año": "2017",
            "titulo": "AMD Ryzen",
            "descripcion": "Familia de procesadores que revitalizó la competitividad de AMD con mejoras en rendimiento por núcleo y eficiencia.",
            "color": ft.Colors.LIGHT_GREEN,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/2017-amd%20ryzen.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/AMD_Ryzen_Serie_1000_Procesador_VARED_R1000_Arquitectura_CPU_ZEN_GPU_VEGA__11-19%2019_02.mp4"
        },
        {
            "año": "2024",
            "titulo": "AMD Zen 5 (Ryzen 9000)",
            "descripcion": "Generación reciente de AMD con mejoras en IPC, eficiencia energética y soporte para nuevas plataformas.",
            "color": ft.Colors.LIME,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/2024-amd%20zen%205.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/AMD_Ryzen_Serie_1000_Procesador_VARED_R1000_Arquitectura_CPU_ZEN_GPU_VEGA__11-19%2019_02.mp4"
        },
        {
            "año": "2025",
            "titulo": "Intel 15ª Generación (Arrow Lake)",
            "descripcion": "Generación reciente de Intel con arquitectura híbrida P/E y mejoras en rendimiento y eficiencia.",
            "color": ft.Colors.GREY,
            "imagen": "https://raw.githubusercontent.com/luz2929/imagenes-abp/refs/heads/main/imagenes/2025-intel%2015.jpg",
            "video": "https://github.com/SNFGK3022/videos-linea-del-tiempo/raw/refs/heads/main/Procesador_Intel_Decimoquinta_Generacion_Ero_Ulake_2025_Alto_Rendimiento_y_Eficiencia_Energetica__11-20%2016_38.mp4"
        }
    ]

    def crear_media(evento):
        img = None
        video = None

        if "imagen" in evento:
            img = ft.Image(
                src=evento["imagen"],
                width=160,
                height=120,
                fit=ft.ImageFit.COVER,
                border_radius=8,
            )

        if "video" in evento:
            video = ft.Video(
                playlist=[ft.VideoMedia(evento["video"])],
                width=300,
                height=170,
                show_controls=True,
            )

        if img and video:
            return ft.Row([
                ft.Container(content=img, width=150, height=120),
                ft.Container(width=12),
                ft.Container(content=video, width=300)
            ], alignment=ft.MainAxisAlignment.START)
        elif video:
            return ft.Container(content=video)
        elif img:
            return ft.Container(content=img)
        else:
            return None


    def crear_evento(evento, index):
        media_control = crear_media(evento)

        detalle_content = [
            ft.Text(evento["descripcion"], size=14, color=ft.Colors.WHITE70),
        ]

        if media_control:
            detalle_content.append(ft.Container(height=10))
            detalle_content.append(media_control)
        
        detalle = ft.Container(
            content=ft.Column(detalle_content),
            visible=False,
                animate_opacity=ft.Animation(300, "easeOut"),
        )
        
        def toggle_detalle(e):
            detalle.visible = not detalle.visible
            detalle.opacity = 1 if detalle.visible else 0
            page.update()
        
        return ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ft.Column([
                        ft.Container(height=20),
                        ft.Container(
                            width=20,
                            height=20,
                            border_radius=10,
                            bgcolor=evento["color"],
                                animate_scale=ft.Animation(300, "bounceOut"),
                        ),
                        ft.Container(
                            width=4,
                            height=150 if not detalle.visible else 400,
                            bgcolor=ft.Colors.GREY_700 if index < len(eventos) - 1 else ft.Colors.TRANSPARENT,
                                animate_size=ft.Animation(300, "easeOut"),
                        ),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    width=50,
                ),
                ft.Container(
                    content=ft.Column([
                        ft.Text(evento["año"], size=20, weight=ft.FontWeight.BOLD, color=evento["color"]),
                        ft.Text(evento["titulo"], size=16, weight=ft.FontWeight.W_500),
                        ft.Text("👁️ Click para ver más", size=12, color=ft.Colors.GREY_400, italic=True),
                        detalle,
                    ]),
                    padding=10,
                    border_radius=10,
                    bgcolor=ft.Colors.ON_SURFACE_VARIANT,
                    expand=True,
                    on_click=toggle_detalle,
                        animate=ft.Animation(300, "easeOut"),
                )
            ], spacing=10),
            margin=ft.margin.only(bottom=10),
        )
    
    timeline = ft.Column([
        ft.Text("Historia de la Computación", size=30, weight=ft.FontWeight.BOLD),
        ft.Text("El exito de los microprocesadores", size=16, color=ft.Colors.GREY_400),
        ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
        *[crear_evento(evento, i) for i, evento in enumerate(eventos)]
    ])
    
    page.add(timeline)

ft.app(target=main)
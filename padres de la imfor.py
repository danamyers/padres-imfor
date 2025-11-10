import flet as ft
import flet_video as fv

def main(page: ft.Page):
    page.title = "padres de la informatica"
    page.bgcolor = ft.Colors.BLACK87
    
    videos = [
        {
            "titulo":"Alan Turing"
            "descripcion":"Alan Turing es un célebre matemático, conocido sobre todo por crear la máquina Enigma durante la Segunda Guerra Mundial"
            "video":
        },
        {
            "titulo":"Claude Shannon"
            "descripcion":"Claude Elwood Shannon fue un matemático, ingeniero eléctrico y criptógrafo estadounidense considerado el padre de la teoría de la información por sentar las bases de la era de la información"
            "video":
        },
        {
            "titulo":"Marvin Minsky"
            "descripcion":"Marvin Lee Minsky ​ fue un científico estadounidense es considerado uno de los padres de la inteligencia artificial"
            "video":
        },
    ]
    
    indice_actual = [0]  # empieza en el primer video
    contenedor = ft.Container(width=700, height=600)
    
    boton_anterior = ft.ElevatedButton("⏮ Anterior", width=150)
    boton_siguiente = ft.ElevatedButton("Siguiente ⏭", width=150)
    
    def mostrar_video():
    vid = videos[indice_actual[0]]
    contenedor.content = ft.Column(
        [
            fv.Video(
                expand=True,
                playlist=[fv.VideoMedia(vid["video"])],
                width=600,
                height=350,
                autoplay=True,
                show_controls=True,
            ),
            ft.Text(
                vid["titulo"],
                size=28,
                weight=ft.FontWeight.BOLD,
                color=ft.Colors.WHITE
            ),
            ft.Text(
                vid["descripcion"],
                size=16,
                italic=True,
                text_align=ft.TextAlign.CENTER,
                color=ft.Colors.WHITE70
            ),
            ft.Row(
                [boton_anterior, boton_siguiente],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=40
            )
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15
    )
    page.update()

def anterior_click(e):
    indice_actual[0] = (indice_actual[0] - 1) % len(videos)
    mostrar_video()

def siguiente_click(e):
    indice_actual[0] = (indice_actual[0] + 1) % len(videos)
    mostrar_video()

boton_anterior.on_click = anterior_click
boton_siguiente.on_click = siguiente_click


import flet as ft;
#from flet.buttons import RoundedRectangleBorder

def main(page : ft.Page):
    page.fonts = {
        "Papyrus" : "/storage/data/fonts/papyrus.ttf",
    }

#Configs base

    page.theme = ft.Theme(
        font_family="Papyrus"
    )

    page.title = "Conversor usando o fetle :3"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    titlue = ft.Text("Conversor de Temperatura", size=36)
    resultado = ft.Text(size=32)

    def calc_call(e):
        value = float(convValor.value)
        if radioGr.value == "c-f":
            calcCel_Fah(value)
        elif radioGr.value == "f-c":
            calcFah_Cel(value)
        else:
            resultado.value = "Número inválido inserido..."

    #Funções para as conversões.
    def calcFah_Cel(f):
        cel = (f - 32) * 5/9
        resultado.value = f"A temperatura de {f} em celsius é {cel}"
        page.update()

    def calcCel_Fah(c):
        fah = (c * 9/5) + 32
        resultado.value = f"A temperatura de {c} em fahrenheit é {fah}."
        page.update()

#Elementos do coiso????????????????
    convValor = ft.TextField(
        label="Valor a Converter:",
        height=100,
        width=200,
        border= ft.InputBorder.OUTLINE,
        border_color= ft.Colors.RED,
        color= ft.Colors.BLUE,
        value="0",
        text_align=ft.TextAlign.CENTER        
    )
    radioGr = ft.RadioGroup(
        content=ft.Column(
            [
                ft.Radio(value="c-f", label="Celsius p/ Fahrenheit"),
                ft.Radio(value="f-c", label="Fahrenheit p/ Celsius")
            ]
        )
    )
    btnCalc = ft.ElevatedButton(text="Calcular", on_click=calc_call)

#Finaliza o programa e renderiza
    page.add(titlue, convValor, radioGr, resultado, btnCalc)

ft.app(main)
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button


class CaloriasApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.peso = TextInput(hint_text='Peso (kg)', input_filter='float')
        self.altura = TextInput(hint_text='Altura (cm)', input_filter='float')
        self.idade = TextInput(hint_text='Idade', input_filter='int')

        self.atividade = Spinner(
            text='Selecione o nível de atividade',
            values=('Sedentário', 'Leve', 'Moderado', 'Intenso')
        )

        self.resultado = Label(text='Calorias diárias: ')

        botao = Button(text='Calcular')
        botao.bind(on_press=self.calcular)

        self.layout.add_widget(self.peso)
        self.layout.add_widget(self.altura)
        self.layout.add_widget(self.idade)
        self.layout.add_widget(self.atividade)
        self.layout.add_widget(botao)
        self.layout.add_widget(self.resultado)

        return self.layout

    def calcular(self, instance):
        try:
            peso = float(self.peso.text)
            altura = float(self.altura.text)
            idade = int(self.idade.text)

            tmb = 655 + (9.6 * peso) + (1.8 * altura) - (4.7 * idade)

            fatores = {
                'Sedentário': 1.2,
                'Leve': 1.375,
                'Moderado': 1.55,
                'Intenso': 1.725
            }

            fator = fatores.get(self.atividade.text, 1.2)
            calorias = tmb * fator

            self.resultado.text = f'Calorias diárias: {calorias:.0f} kcal'

        except:
            self.resultado.text = 'Preencha todos os campos corretamente'


CaloriasApp().run()

import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit, QGridLayout, QVBoxLayout

app = QApplication(sys.argv)
janela = QWidget()
janela.resize(400, 600)
janela.setWindowTitle('Calculadora')

with open("calculadora.css", "r") as file:
    app.setStyleSheet(file.read())

def exibir_no_display(x):
    Display.setText(Display.text() + x)

def calcular():
    try:
        resultado = eval(Display.text().replace('X', '*').replace(',', '.'))
        Display.setText(str(resultado))
    except:
        Display.setText("Erro")

def LimpaTela():
    Display.setText('')

# Layout principal
layout_principal = QVBoxLayout()

# Display
Display = QLineEdit()
Display.setFixedHeight(60)
layout_principal.addWidget(Display)

# Grid dos botões
grid = QGridLayout()

botoes = [
    ('AC', LimpaTela), ('<-', None), ('%', lambda: exibir_no_display('%')), ('/', lambda: exibir_no_display('/')),
    ('7', lambda: exibir_no_display('7')), ('8', lambda: exibir_no_display('8')), ('9', lambda: exibir_no_display('9')), ('X', lambda: exibir_no_display('X')),
    ('4', lambda: exibir_no_display('4')), ('5', lambda: exibir_no_display('5')), ('6', lambda: exibir_no_display('6')), ('-', lambda: exibir_no_display('-')),
    ('1', lambda: exibir_no_display('1')), ('2', lambda: exibir_no_display('2')), ('3', lambda: exibir_no_display('3')), ('+', lambda: exibir_no_display('+')),
    ('e', None), ('0', lambda: exibir_no_display('0')), (',', lambda: exibir_no_display(',')), ('=', calcular)
]

linha = 0
coluna = 0

for texto, func in botoes:
    botao = QPushButton(texto)
    botao.setMinimumHeight(60)  # deixa os botões maiores

    if texto in ['AC', '%', '/', 'X', '-', '+']:
        botao.setStyleSheet("color: orange;")

    if texto == '=':
        botao.setStyleSheet("color: white; background-color: orange")

    if func:
        botao.clicked.connect(func)

    grid.addWidget(botao, linha, coluna)

    coluna += 1
    if coluna > 3:
        coluna = 0
        linha += 1

layout_principal.addLayout(grid)
janela.setLayout(layout_principal)

janela.show()
app.exec()
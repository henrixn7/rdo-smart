import sys

from PySide6.QtWidgets import QApplication

from app.ui.funcionarios_window import FuncionariosWindow

app = QApplication(sys.argv)

janela = FuncionariosWindow()
janela.resize(900, 600)
janela.show()

sys.exit(app.exec())
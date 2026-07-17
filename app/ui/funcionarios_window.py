from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFormLayout,
    QLineEdit,
    QComboBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHBoxLayout,
)


class FuncionariosWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Funcionários")

        layout = QVBoxLayout()

        form = QFormLayout()

        self.nome = QLineEdit()
        self.matricula = QLineEdit()
        self.empresa = QLineEdit()
        self.funcao = QLineEdit()

        self.status = QComboBox()
        self.status.addItems(["Ativo", "Inativo"])

        form.addRow("Nome", self.nome)
        form.addRow("Matrícula", self.matricula)
        form.addRow("Empresa", self.empresa)
        form.addRow("Função", self.funcao)
        form.addRow("Status", self.status)

        layout.addLayout(form)

        botoes = QHBoxLayout()

        self.btn_novo = QPushButton("Novo")
        self.btn_salvar = QPushButton("Salvar")
        self.btn_excluir = QPushButton("Excluir")

        botoes.addWidget(self.btn_novo)
        botoes.addWidget(self.btn_salvar)
        botoes.addWidget(self.btn_excluir)

        layout.addLayout(botoes)

        self.tabela = QTableWidget()
        self.tabela.setColumnCount(6)
        self.tabela.setHorizontalHeaderLabels([
            "ID",
            "Nome",
            "Matrícula",
            "Empresa",
            "Função",
            "Status"
        ])

        layout.addWidget(self.tabela)

        self.setLayout(layout)
import sqlite3

def login(usuario, senha):
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE usuarios (
            usuario TEXT,
            senha TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO usuarios VALUES ('admin', '123456')"
    )

    # Parâmetros são enviados separadamente e tratados como valores,
    # não como parte da instrução SQL.
    cursor.execute(
        "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?",
        (usuario, senha),
    )
    resultado = cursor.fetchone()

    conexao.close()
    return resultado is not None

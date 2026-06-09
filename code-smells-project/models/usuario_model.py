from database import get_db


def _row_to_dict(row, include_password=False):
    data = {
        "id": row["id"],
        "nome": row["nome"],
        "email": row["email"],
        "tipo": row["tipo"],
        "criado_em": row["criado_em"],
    }
    if include_password:
        data["senha"] = row["senha"]
    return data


def get_todos_usuarios():
    cursor = get_db().cursor()
    cursor.execute("SELECT * FROM usuarios")
    return [_row_to_dict(row, include_password=True) for row in cursor.fetchall()]


def get_usuario_por_id(usuario_id):
    cursor = get_db().cursor()
    cursor.execute("SELECT * FROM usuarios WHERE id = ?", (usuario_id,))
    row = cursor.fetchone()
    return _row_to_dict(row, include_password=True) if row else None


def login_usuario(email, senha):
    cursor = get_db().cursor()
    cursor.execute(
        "SELECT * FROM usuarios WHERE email = ? AND senha = ?",
        (email, senha),
    )
    row = cursor.fetchone()
    return _row_to_dict(row) if row else None


def criar_usuario(nome, email, senha, tipo="cliente"):
    cursor = get_db().cursor()
    cursor.execute(
        "INSERT INTO usuarios (nome, email, senha, tipo) VALUES (?, ?, ?, ?)",
        (nome, email, senha, tipo),
    )
    get_db().commit()
    return cursor.lastrowid

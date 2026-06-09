from config.settings import (
    DISCOUNT_BRONZE,
    DISCOUNT_GOLD,
    DISCOUNT_SILVER,
    TIER_BRONZE,
    TIER_GOLD,
    TIER_SILVER,
)
from database import get_db


def _fetch_pedidos_with_items(where_clause="", params=()):
    cursor = get_db().cursor()
    cursor.execute(
        f"""
        SELECT
            p.id AS pedido_id,
            p.usuario_id,
            p.status,
            p.total,
            p.criado_em,
            ip.produto_id,
            ip.quantidade,
            ip.preco_unitario,
            pr.nome AS produto_nome
        FROM pedidos p
        LEFT JOIN itens_pedido ip ON ip.pedido_id = p.id
        LEFT JOIN produtos pr ON pr.id = ip.produto_id
        {where_clause}
        ORDER BY p.id
        """,
        params,
    )

    pedidos = {}
    for row in cursor.fetchall():
        pedido_id = row["pedido_id"]
        if pedido_id not in pedidos:
            pedidos[pedido_id] = {
                "id": pedido_id,
                "usuario_id": row["usuario_id"],
                "status": row["status"],
                "total": row["total"],
                "criado_em": row["criado_em"],
                "itens": [],
            }
        if row["produto_id"] is not None:
            pedidos[pedido_id]["itens"].append(
                {
                    "produto_id": row["produto_id"],
                    "produto_nome": row["produto_nome"] or "Desconhecido",
                    "quantidade": row["quantidade"],
                    "preco_unitario": row["preco_unitario"],
                }
            )
    return list(pedidos.values())


def criar_pedido(usuario_id, itens):
    db = get_db()
    cursor = db.cursor()
    total = 0

    for item in itens:
        cursor.execute(
            "SELECT * FROM produtos WHERE id = ?",
            (item["produto_id"],),
        )
        produto = cursor.fetchone()
        if produto is None:
            return {"erro": f"Produto {item['produto_id']} não encontrado"}
        if produto["estoque"] < item["quantidade"]:
            return {"erro": f"Estoque insuficiente para {produto['nome']}"}
        total += produto["preco"] * item["quantidade"]

    cursor.execute(
        "INSERT INTO pedidos (usuario_id, status, total) VALUES (?, 'pendente', ?)",
        (usuario_id, total),
    )
    pedido_id = cursor.lastrowid

    for item in itens:
        cursor.execute(
            "SELECT preco FROM produtos WHERE id = ?",
            (item["produto_id"],),
        )
        produto = cursor.fetchone()
        cursor.execute(
            """
            INSERT INTO itens_pedido (pedido_id, produto_id, quantidade, preco_unitario)
            VALUES (?, ?, ?, ?)
            """,
            (pedido_id, item["produto_id"], item["quantidade"], produto["preco"]),
        )
        cursor.execute(
            "UPDATE produtos SET estoque = estoque - ? WHERE id = ?",
            (item["quantidade"], item["produto_id"]),
        )

    db.commit()
    return {"pedido_id": pedido_id, "total": total}


def get_pedidos_usuario(usuario_id):
    return _fetch_pedidos_with_items("WHERE p.usuario_id = ?", (usuario_id,))


def get_todos_pedidos():
    return _fetch_pedidos_with_items()


def atualizar_status_pedido(pedido_id, novo_status):
    cursor = get_db().cursor()
    cursor.execute(
        "UPDATE pedidos SET status = ? WHERE id = ?",
        (novo_status, pedido_id),
    )
    get_db().commit()
    return True


def relatorio_vendas():
    cursor = get_db().cursor()

    cursor.execute("SELECT COUNT(*) FROM pedidos")
    total_pedidos = cursor.fetchone()[0]

    cursor.execute("SELECT SUM(total) FROM pedidos")
    faturamento = cursor.fetchone()[0] or 0

    cursor.execute("SELECT COUNT(*) FROM pedidos WHERE status = 'pendente'")
    pendentes = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM pedidos WHERE status = 'aprovado'")
    aprovados = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM pedidos WHERE status = 'cancelado'")
    cancelados = cursor.fetchone()[0]

    desconto = 0
    if faturamento > TIER_GOLD:
        desconto = faturamento * DISCOUNT_GOLD
    elif faturamento > TIER_SILVER:
        desconto = faturamento * DISCOUNT_SILVER
    elif faturamento > TIER_BRONZE:
        desconto = faturamento * DISCOUNT_BRONZE

    return {
        "total_pedidos": total_pedidos,
        "faturamento_bruto": round(faturamento, 2),
        "desconto_aplicavel": round(desconto, 2),
        "faturamento_liquido": round(faturamento - desconto, 2),
        "pedidos_pendentes": pendentes,
        "pedidos_aprovados": aprovados,
        "pedidos_cancelados": cancelados,
        "ticket_medio": round(faturamento / total_pedidos, 2) if total_pedidos > 0 else 0,
    }

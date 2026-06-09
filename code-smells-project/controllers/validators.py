from config.settings import VALID_CATEGORIES


def validate_produto_payload(dados, require_all=True):
    if not dados:
        return ["Dados inválidos"]

    errors = []
    if require_all or "nome" in dados:
        if not dados.get("nome"):
            errors.append("Nome é obrigatório")
        elif len(dados["nome"]) < 2:
            errors.append("Nome muito curto")
        elif len(dados["nome"]) > 200:
            errors.append("Nome muito longo")

    if require_all or "preco" in dados:
        preco = dados.get("preco")
        if preco is None and require_all:
            errors.append("Preço é obrigatório")
        elif preco is not None and preco < 0:
            errors.append("Preço não pode ser negativo")

    if require_all or "estoque" in dados:
        estoque = dados.get("estoque")
        if estoque is None and require_all:
            errors.append("Estoque é obrigatório")
        elif estoque is not None and estoque < 0:
            errors.append("Estoque não pode ser negativo")

    categoria = dados.get("categoria", "geral")
    if categoria not in VALID_CATEGORIES:
        errors.append(f"Categoria inválida. Válidas: {VALID_CATEGORIES}")

    return errors

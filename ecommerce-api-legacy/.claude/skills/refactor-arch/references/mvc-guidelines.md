# Guidelines de Arquitetura MVC

## Princípios

- **Model:** dados, persistência, queries parametrizadas. Sem HTTP.
- **View/Routes:** mapeamento URL → controller. Sem lógica de negócio.
- **Controller:** orquestra request → validação → model → response. Sem SQL direto.
- **Config:** secrets e settings via env vars ou módulo dedicado.
- **Middleware:** error handling, logging, auth centralizados.

## Estrutura alvo — Python/Flask

```
src/                          # ou raiz para projetos pequenos
├── app.py                    # composition root (cria app, registra blueprints)
├── config/
│   └── settings.py           # SECRET_KEY, DEBUG, DATABASE via os.environ
├── models/
│   ├── produto_model.py      # queries e entidades por domínio
│   └── usuario_model.py
├── controllers/
│   ├── produto_controller.py # handlers: valida input, chama model, retorna jsonify
│   └── pedido_controller.py
├── views/
│   └── routes.py             # Blueprints / add_url_rule → controller functions
├── middlewares/
│   └── error_handler.py      # @app.errorhandler(Exception)
└── database.py               # conexão e init schema
```

## Estrutura alvo — Node.js/Express

```
src/
├── app.js                    # composition root
├── config/
│   └── settings.js           # port, keys from process.env
├── models/
│   ├── userModel.js
│   └── courseModel.js
├── controllers/
│   ├── checkoutController.js
│   └── reportController.js
├── routes/
│   └── index.js              # app.use('/api', router)
├── middlewares/
│   └── errorHandler.js
└── services/                 # opcional: payment, notification
    └── paymentService.js
```

## Responsabilidades por camada

| Camada | Pode | Não pode |
|--------|------|----------|
| Model | CRUD, queries parametrizadas, regras de domínio puras | `request`, `jsonify`, `res.send` |
| Controller | Validar input HTTP, chamar models, montar response | SQL inline, rotas |
| View/Routes | Registrar paths e HTTP methods | Lógica de negócio, queries |
| Config | Ler env, defaults seguros | Secrets hardcoded |
| Middleware | Tratar erros globais, logging | Lógica de domínio |

## Projetos parcialmente organizados (task-manager-api)

Não destrua organização existente desnecessariamente. Melhorias típicas:
- Extrair validação duplicada de routes → controllers ou validators
- Mover lógica de serialização repetida → model methods
- Config via `settings.py` + env vars
- Substituir `Model.query.get()` deprecated
- Conectar `NotificationService` via controller, não inline

## Error handling centralizado

**Flask:**
```python
@app.errorhandler(Exception)
def handle_error(e):
    return jsonify({"erro": str(e)}), 500
```

**Express:**
```javascript
app.use((err, req, res, next) => {
  res.status(err.status || 500).json({ error: err.message });
});
```

## Config segura

```python
# config/settings.py
import os
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
DEBUG = os.environ.get("DEBUG", "false").lower() == "true"
```

```javascript
// config/settings.js
module.exports = {
  port: process.env.PORT || 3000,
  paymentGatewayKey: process.env.PAYMENT_GATEWAY_KEY || "",
};
```

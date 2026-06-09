from flask import jsonify


def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(_error):
        return jsonify({"error": "Recurso não encontrado"}), 404

    @app.errorhandler(Exception)
    def internal_error(error):
        app.logger.exception(error)
        return jsonify({"error": "Erro interno do servidor"}), 500

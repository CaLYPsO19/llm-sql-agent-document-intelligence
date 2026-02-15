# from flask import render_template, jsonify

# def register_error_handlers(app):
#     @app.errorhandler(404)
#     def not_found(e):
#       if app.config.get('JSON_ERRORS', False):
#         return jsonify({'error': 'Not Found'}), 404
#     return render_template('404.html'), 404


# @app.errorhandler(500)
# def server_error(e):
#     if app.config.get('JSON_ERRORS', False):
#         return jsonify({'error': 'Internal Server Error'}), 500
#     return render_template('500.html'), 500

from flask import jsonify

def register_error_handlers(app):

    @app.errorhandler(404)
    def not_found_error(error):
        return jsonify({"error": "Not Found"}), 404

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({"error": "Internal Server Error"}), 500



class SecurityMiddleware:
    def __init__(self, app):
        self.app = app


def __call__(self, environ, start_response):
    ip = environ.get('REMOTE_ADDR')
    blocked = []
    if ip in blocked:
        start_response('403 FORBIDDEN', [('Content-Type', 'text/plain')])
        return [b'Forbidden']
    return self.app(environ, start_response)
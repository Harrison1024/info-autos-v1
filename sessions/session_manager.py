class SessionManager:

    def __init__(self):
        self._sesiones = {}

    def crear(self, chat_id, data):
        self._sesiones[chat_id] = data

    def obtener(self, chat_id):
        return self._sesiones.get(chat_id)

    def existe(self, chat_id):
        return chat_id in self._sesiones

    def eliminar(self, chat_id):
        self._sesiones.pop(chat_id, None)


session_manager = SessionManager()


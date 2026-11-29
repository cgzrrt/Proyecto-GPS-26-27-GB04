from app import create_app


def test_csrf_activo_rechaza_post_sin_token():
    app = create_app({"TESTING": True})

    @app.route("/prueba-csrf", methods=["POST"])
    def ruta_prueba():
        return "ok", 200

    client = app.test_client()
    respuesta = client.post("/prueba-csrf")
    assert respuesta.status_code == 400
import os
from flask import Flask, jsonify

app = Flask(__name__)

# Catálogo simulado de documentos administrativos (resuelve el problema de versiones dispersas)
DOCUMENTOS_SIMULADOS = [
    {
        "id": "DOC-001",
        "titulo": "Manual de Procedimientos Administrativos",
        "categoria": "Normativa Interna",
        "version": "2.1",
        "estado": "Vigente"
    },
    {
        "id": "DOC-002",
        "titulo": "Protocolo de Gestión Documental y Archivo",
        "categoria": "Gestión Documental",
        "version": "1.4",
        "estado": "Vigente"
    },
    {
        "id": "DOC-003",
        "titulo": "Política de Seguridad de la Información",
        "categoria": "Seguridad y Cumplimiento",
        "version": "3.0",
        "estado": "Vigente"
    },
    {
        "id": "DOC-004",
        "titulo": "Guía de Compras y Contrataciones Menores",
        "categoria": "Finanzas y Adquisiciones",
        "version": "1.2",
        "estado": "En revisión"
    }
]


@app.route("/health", methods=["GET"])
def health():
    """Endpoint de verificación de salud del servicio API."""
    return jsonify({
        "status": "ok",
        "service": "api-catalogo-documentos",
        "environment": os.getenv("APP_ENV", "development")
    }), 200


@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    """Entrega el catálogo simulado de documentos y sus categorías."""
    return jsonify({
        "catalogo": os.getenv("CATALOG_TITLE", "Catálogo Documental Administrativo"),
        "total": len(DOCUMENTOS_SIMULADOS),
        "documentos": DOCUMENTOS_SIMULADOS
    }), 200


if __name__ == "__main__":
    puerto = int(os.getenv("API_INTERNAL_PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
cd ~/tareas-iacc/semana-6

cat << 'EOF' > README.md
# Catálogo Documental Administrativo — Arquitectura DevOps (Semana 6)

Solución web contenerizada y orquestada bajo enfoque DevOps en entorno local controlado (WSL + Docker), compuesta por un servicio backend en Python/Flask (`api`) y un servidor web/proxy inverso en Nginx (`frontend`), con integración continua definida en GitHub Actions.

---

## 1. Arquitectura y Estructura del Proyecto

El sistema separa la presentación y el enrutamiento HTTP (`frontend`) de la lógica de negocio (`api`) mediante una red interna privada (`devops-net`), sin exponer directamente el puerto del backend al equipo host.

```text
semana-6/
├── api/
│   ├── src/                 # Código fuente de la API Flask (/health y /api/documentos)
│   ├── tests/               # Pruebas unitarias automatizadas con pytest
│   ├── Dockerfile           # Imagen del servicio backend (python:3.11-slim)
│   └── requirements.txt     # Dependencias Python (Flask, pytest)
├── frontend/
│   ├── src/                 # Interfaz web HTML/CSS/JS del catálogo documental
│   ├── nginx.conf           # Configuración de proxy inverso hacia http://api:5000
│   └── Dockerfile           # Imagen del servicio frontend (nginx:alpine)
├── config/                  # Archivos de configuración montados en modo solo lectura
├── .github/workflows/
│   └── ci-pipeline.yml      # Pipeline de Integración Continua (GitHub Actions)
├── docker-compose.yml       # Orquestación declarativa de servicios, red y healthchecks
├── .env.example             # Plantilla de variables de entorno sin valores sensibles
├── .gitignore               # Exclusión de archivos locales, cachés y secretos (.env)
└── README.md                # Documentación técnica y guía operativa
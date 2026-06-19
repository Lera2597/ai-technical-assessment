# Nombre del Proyecto

API construida con FastAPI + PostgreSQL, dockerizada.

## Requisitos previos
- Docker
- Docker Compose

## Instalación y ejecución

1. Clona el repositorio
```bash
git clone https://github.com/Lera2597/ai-technical-assessment.git
cd tu-repo
```

2. Crea tu archivo de variables de entorno
```bash
cp infra/.env.example infra/.env
```
Edita `infra/.env` con tus propios valores (usuario, password, etc.)

3. Levanta los contenedores
```bash
cd infra
docker compose up -d --build
```

4. Verifica que esté corriendo
```bash
docker ps
```

5. La API estará disponible en:
- http://localhost:8000
- Documentación interactiva: http://localhost:8000/docs

## Detener los contenedores
```bash
docker compose down
```

## Estructura del proyecto
```
api/            → Código de la aplicación FastAPI
infra/          → docker-compose.yml y variables de entorno
docs/           → Documentación adicional
tests/          → Pruebas
```
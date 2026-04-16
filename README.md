# Sócrates — Asistente Socrático de Estudio

> "No te doy la respuesta, te guío a encontrarla."

Prototipo de asistente de estudio basado en IA que responde preguntas
**exclusivamente** del libro *Fundamentos de Informática* (Gregorio Fernández
& Fernando Sáez Vacas), citando página y párrafo exactos.

Usa el **método socrático**: en lugar de dar la respuesta completa, da pistas
y formula preguntas de seguimiento para que el estudiante piense.

## Stack

| Capa     | Tecnología                    |
|----------|-------------------------------|
| Frontend | React 18 + Vite              |
| Backend  | Python 3.12 + FastAPI        |
| IA       | Google Gemini 2.5 Flash      |
| Infra    | Docker Compose               |

## Arquitectura (Hexagonal simplificada)

```
backend/app/
├── domain/          # Modelos puros (Question, Answer, PageReference)
├── application/     # Casos de uso (ask_question)
├── infrastructure/  # Adaptadores (pdf_reader, gemini_client)
└── api/             # Puerto HTTP (FastAPI routes)
```

## Inicio rápido

### 1. Requisitos
- Docker y Docker Compose instalados
- API Key de Google Gemini ([obtener aquí](https://aistudio.google.com/apikey))

### 2. Setup

```bash
# Copiar .env y crear carpeta data
make setup

# Editar .env y pegar tu API key
nano .env    # → GEMINI_API_KEY=AIzaSy...

# Copiar el PDF a data/
cp Fundamentos_de_informatica_copy.pdf data/
```

### 3. Levantar

```bash
make build   # Construir imágenes (solo la primera vez)
make up      # Levantar servicios
```

### 4. Usar

Abre **http://localhost:5173** y pregunta sobre informática.

## Comandos útiles

```bash
make help       # Ver todos los comandos disponibles
make logs       # Ver logs en tiempo real
make down       # Apagar todo
make restart    # Reiniciar
make clean      # Limpiar todo
```



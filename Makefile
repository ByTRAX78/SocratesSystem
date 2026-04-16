.PHONY: up down build logs restart clean

# ── Principal ──────────────────────────────────────────
up: ## Levantar todo (primera vez usa 'make build' antes)
	docker compose up

build: ## Construir imágenes
	docker compose build

down: ## Apagar todo
	docker compose down

restart: ## Reiniciar servicios
	docker compose restart

# ── Desarrollo ─────────────────────────────────────────
logs: ## Ver logs en tiempo real
	docker compose logs -f

logs-back: ## Solo logs del backend
	docker compose logs -f backend

logs-front: ## Solo logs del frontend
	docker compose logs -f frontend

shell-back: ## Abrir shell en el backend
	docker compose exec backend bash

shell-front: ## Abrir shell en el frontend
	docker compose exec frontend sh

# ── Setup ──────────────────────────────────────────────
setup: ## Copiar .env.example → .env y crear carpeta data
	@test -f .env || cp .env.example .env
	@mkdir -p data
	@echo ""
	@echo "✅ Archivo .env creado. Agrega tu GEMINI_API_KEY ahí."
	@echo "📄 Copia el PDF a la carpeta data/"
	@echo ""

clean: ## Limpiar todo (contenedores, imágenes, volúmenes)
	docker compose down -v --rmi local

# ── Help ───────────────────────────────────────────────
help: ## Mostrar esta ayuda
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

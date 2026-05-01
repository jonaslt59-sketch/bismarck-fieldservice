up:
	docker compose up -d --build

down:
	docker compose down -v

migrate:
	docker compose exec backend alembic upgrade head

seed:
	docker compose exec backend python -m app.seed

run: up migrate seed

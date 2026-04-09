newapp:
	docker compose run --rm web python manage.py startapp $(name)

migrate:
	docker compose run --rm web python manage.py migrate

migrations:
	docker compose run --rm web python manage.py makemigrations

shell:
	docker compose run --rm web python manage.py shell

superuser:
	docker compose run --rm web python manage.py createsuperuser

up:
	docker compose up

up-d:
	docker compose up -d

down:
	docker compose down

build:
	docker compose build

logs:
	docker compose logs	

restart:
	docker compose restart
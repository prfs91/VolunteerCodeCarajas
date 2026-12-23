# Como rodar o projeto

Funciona no Linux, no Windows e no macOS. Você precisa de Git e de Python 3.11 ou mais novo.

## Sem Docker

```bash
git clone https://github.com/prfs91/VolunteerCodeCarajas.git
cd VolunteerCodeCarajas
python3 iniciar.py
```

No Windows, use `python iniciar.py`. O script cria o ambiente virtual, instala as dependências,
cria o `.env` e inicia o sistema em <http://127.0.0.1:8000>.

Para criar o primeiro usuário, pare com `Ctrl+C` e rode:

```bash
.venv/bin/python manage.py createsuperuser
```

No Windows: `.venv\Scripts\python manage.py createsuperuser`.

## Com Docker e PostgreSQL

Com o `.env` criado pelo passo anterior:

```bash
docker compose up --build -d
docker compose exec web python manage.py createsuperuser
```

Para parar: `docker compose down`. **Não use `down -v`**: a opção `-v` apaga o banco e os documentos.

## Testes

```bash
.venv/bin/python manage.py test
```

FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Usuário sem privilégios e pasta dos documentos, que recebe um volume próprio
RUN addgroup --system django \
    && adduser --system --ingroup django django \
    && install -d -o django -g django -m 700 /dados/documentos

# Dependências antes do código, para aproveitar o cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Reúne CSS e imagens. Os valores abaixo só existem durante este comando.
RUN SECRET_KEY=somente-no-build DATABASE_URL=sqlite:///:memory: python manage.py collectstatic --noinput

USER django

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate --noinput && exec gunicorn sistema_carajas.wsgi:application --bind 0.0.0.0:8000 --workers 2 --no-control-socket"]

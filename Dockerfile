FROM python:3.11

WORKDIR /app

COPY . /app

RUN pip install -r requirements.txt

# شغّل البايبلاين
# استنى 5 دقائق
# كرر العمليه

CMD ["sh", "-c", "while true; do python -m src.pipeline; sleep 300; done"]
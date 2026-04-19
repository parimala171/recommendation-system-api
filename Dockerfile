FROM python:3.10

WORKDIR /app
COPY . .

RUN pip install -r requirements.txt

RUN python retrain.py

EXPOSE 5050

CMD ["python", "app.py"]
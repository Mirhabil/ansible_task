FROM python:3.9
WORKDIR /app
COPY flask_app/ /app
RUN pip install flask mysql-connector-python
CMD ["python", "app.py"]

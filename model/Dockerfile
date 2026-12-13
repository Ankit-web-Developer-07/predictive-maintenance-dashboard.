FROM python:3.13

WORKDIR /app

COPY . .

RUN pip install fastapi uvicorn joblib numpy scikit-learn pandas

CMD ["python","-m","uvicorn","app:app","--host","0.0.0.0","--port","8000"]
FROM python:3.13

WORKDIR /app

COPY . .

RUN pip install streamlit

CMD ["python","-m","streamlit","run","app.py","--server.address=0.0.0.0"]
FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn
COPY app.py QueryProcessor.py llm.py vectorstore.py embedder.py ./
COPY templates templates
COPY static static
USER 65534
CMD ["gunicorn","--bind","0.0.0.0:8000","--timeout","90","app:app"]

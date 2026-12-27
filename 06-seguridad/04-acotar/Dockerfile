FROM python:3.14-slim
RUN apt-get update && apt-get install -y libatomic1
RUN pip install playwright && playwright install --with-deps --only-shell chromium
WORKDIR /navegador

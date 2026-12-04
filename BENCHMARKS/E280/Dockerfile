FROM python:3.12-slim
WORKDIR /lab
COPY . .
RUN pip install --no-cache-dir "cryptography>=41"
CMD ["python3","-I","verify_e280_offline.py","."]

FROM python:3.13-slim

WORKDIR /code
COPY requirements.txt /code
RUN pip install --no-cache-dir -r /code/requirements.txt
COPY app /code/app

# 0.0.0.0 accepts connections from outside the container (uvicorn's default only accepts its own)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
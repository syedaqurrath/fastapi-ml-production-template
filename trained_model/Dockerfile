# 1. Start from an official, lightweight Linux image that already has Python installed
FROM python:3.12-slim

# 2. Set the working directory inside the container's virtual hard drive
WORKDIR /code

# 3. Copy only the list of library dependencies into the container first
COPY requirements.txt /code/requirements.txt

# 4. Install the required Python packages inside the container
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# 5. Copy your local app files and weights into the container's file system
COPY ./app /code/app
COPY ./trained_model /code/trained_model

# 6. Tell the container to open up Port 8000 to listen for incoming web requests
EXPOSE 8000

# 7. The exact terminal command the container runs automatically when it boots up
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

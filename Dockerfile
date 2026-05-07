FROM python:3.11-slim

# working directory inside container
WORKDIR /app

# copy everything into container
COPY app.py flag.txt run ./

# make sure run is executable
RUN chmod +x run

# install deps (Flask)
RUN pip install --no-cache-dir flask

# expose the port your app uses
EXPOSE 5000

# run your script
CMD ["python3", "app.py"]
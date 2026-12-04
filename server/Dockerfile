# Use an official Python image as a base
FROM python:3.12

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip show gunicorn
# Copy the application code to the container
COPY . .

# Expose the port Flask will run on
EXPOSE 8080

# Define the command to run your app with Gunicorn
# gthread: Pensumhjelp chat requests wait 5-30 s on the model; threads keep the other routes responsive.
# 2 workers: each loads pensum + PydanticAI (~150 MB), and the Cloud Run instance has 512Mi.
CMD ["gunicorn", "-w", "2", "--worker-class", "gthread", "--threads", "8", "-b", "0.0.0.0:8080", "--timeout", "300", "app:app"]
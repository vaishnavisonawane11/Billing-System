# Use official Python image
FROM python:3.12.8-slim

# Set working directory
WORKDIR /myapp

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install -r requirements.txt
 
# Copy project files
COPY . .

# Expose Django port
EXPOSE 3000

# Run Django application
CMD ["python", "manage.py", "runserver", "0.0.0.0:3000"]
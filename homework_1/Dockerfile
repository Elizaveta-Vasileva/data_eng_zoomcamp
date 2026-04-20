# 1. Base image - start from official Python 3.13
FROM python:3.13

# 2. Set working directory inside the container
WORKDIR /app

# 3. Copy your local files into the container
COPY . .

# 4. Install dependencies
RUN pip install pandas sqlalchemy psycopg2-binary pyarrow

# 5. Default command when container starts
CMD ["bash"]
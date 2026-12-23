FROM python:3.14.11-trixie
WORKDIR /WORKDIR
COPY . /WORKDIR
RUN pip install -r requirements.txt
ENTRYPOINT [ "python","./code.py" ]

# docker build -f "/Users/sreejitchakraborty/Documents/personal projects/docker-kubernetes-practice/docker-practice/Containerize a CSV-to-Parquet ETL script/Dockerfile" --tag "localpythonscript:v2" .

# docker run -v "/Users/sreejitchakraborty/Documents/personal projects/docker-kubernetes-practice/docker-practice/Containerize a CSV-to-Parquet ETL script/:/mt" -e op_path="/mt/data.parquet" localpythonscript:v2


# By default docker doesnt have access to laptop fs, so we mount laptop path to docker container.
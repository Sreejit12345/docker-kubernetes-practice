FROM python:3.14.11-trixie
WORKDIR /WORKDIR
COPY . /WORKDIR
RUN pip install -r requirements.txt
EXPOSE 5000
ENTRYPOINT [ "python","./code.py" ]
ENV ip_path="/mt/data.csv"
# only ip_path is haerdcoded in Dockerfile, op file is dynamically provided while running image, we couldve also passed ip_path dynmaically


# port apping and entrypoint is optional here as there is a batch script and not a service

# docker build -f "/Users/sreejitchakraborty/Documents/personal projects/docker-kubernetes-practice/docker-practice/Containerize a CSV-to-Parquet ETL script/Dockerfile" --tag "localpythonscript:v2" .

# docker run -v "/Users/sreejitchakraborty/Documents/personal projects/docker-kubernetes-practice/docker-practice/Containerize a CSV-to-Parquet ETL script/:/mt" -e op_path="/mt/data.parquet" localpythonscript:v2


# By default docker doesnt have access to laptop fs, so we mount laptop path to docker container.
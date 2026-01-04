FROM python:3.10-slim-bullseye
RUN apt update && apt install -y build-essential python3-dev ssh git nano curl vim apt-transport-https lsb-release ca-certificates && apt update
RUN pip3 install pipenv && mkdir /config
ADD . /TDP-Pathfinder-L2
WORKDIR /TDP-Pathfinder-L2
RUN mkdir /root/.ssh
COPY deploy_key/id_rsa /root/.ssh/id_rsa
COPY deploy_key/id_rsa.pub /root/.ssh/authorized_keys
RUN touch /root/.ssh/known_hosts
RUN ssh-keyscan -H code.getedge.ai >> /root/.ssh/known_hosts
RUN cat /root/.ssh/known_hosts
RUN chmod go-w /root
RUN chmod 700 /root/.ssh
RUN chmod 600 /root/.ssh/id_rsa
RUN pip3 install -r requirements.txt
ARG PORT=6001
ENV PORT_NUMBER=$PORT
EXPOSE $PORT_NUMBER
ARG DEBUG=False
ENV DEBUG_MODE=$DEBUG
ARG CONSUL_HOST=None
ARG CONSUL_PORT=None
ARG CONSUL_PATH=None
ARG CONSUL_HTTP=None
ENV CONSUL_HOST=$CONSUL_HOST
ENV CONSUL_PORT=$CONSUL_PORT
ENV CONSUL_PATH=$CONSUL_PATH
ENV CONSUL_HTTP_SCHEME=$CONSUL_HTTP
ARG L2_CONFIG_PATH=None
ENV L2_CONFIG_PATH=$L2_CONFIG_PATH
ARG SIGNOZ_ENDPOINT=""
ENV OTEL_EXPORTER_OTLP_ENDPOINT=$SIGNOZ_ENDPOINT
ENV OTEL_RESOURCE_ATTRIBUTES=service.name=pathfinder-L2
RUN opentelemetry-bootstrap --action=install
CMD opentelemetry-instrument --traces_exporter otlp_proto_http --metrics_exporter otlp_proto_http python3 run.py -p $PORT_NUMBER -d False


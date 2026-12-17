FROM nginx
EXPOSE 80
MAINTAINER Praveen
LABEL This file is for just texting
COPY devOps_quest.html /usr/share/nginx/html/index.html
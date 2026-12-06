FROM nginx:alpine
COPY frontend/nginx.conf /etc/nginx/conf.d/default.conf
WORKDIR /usr/share/nginx/html

COPY index.html .
COPY style.css .
COPY app.js .
COPY api-config.js .
COPY aniketphoto.png .

EXPOSE 80

FROM nginx:alpine

# Copiar configuración de proxy inverso hacia el servicio 'api'
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copiar archivos estáticos de la interfaz web
COPY src/ /usr/share/nginx/html/

# Exponer puerto interno 80
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
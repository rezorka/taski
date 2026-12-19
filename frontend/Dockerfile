FROM node:22-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --legacy-peer-deps --no-audit --no-fund
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/build/ /usr/share/nginx/html/
RUN sed -i 's/listen  *80;/listen 8000;/g; s/\[::\]:80;/[::]:8000;/g' /etc/nginx/conf.d/default.conf
EXPOSE 8000

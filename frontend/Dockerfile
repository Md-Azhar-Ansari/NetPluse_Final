FROM node:22-alpine AS build
WORKDIR /workspace

COPY frontend/package.json frontend/package-lock.json ./frontend/
WORKDIR /workspace/frontend
RUN npm ci

COPY frontend/ ./
COPY Capstone_project/devices/static/devices/theme-tokens.css \
  /workspace/Capstone_project/devices/static/devices/theme-tokens.css

RUN npm run build:fastapi

FROM nginx:alpine
COPY frontend/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /workspace/frontend/dist /usr/share/nginx/html

EXPOSE 80
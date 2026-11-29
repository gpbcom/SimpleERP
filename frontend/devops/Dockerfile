# syntax=docker/dockerfile:1
# Build context: the repository root (pnpm-lock.yaml lives there).
FROM node:26-alpine AS build
RUN npm install --global corepack@latest && corepack enable
WORKDIR /repo
COPY package.json pnpm-workspace.yaml pnpm-lock.yaml ./
COPY frontend/packages/ frontend/packages/
COPY frontend/devops/ frontend/devops/
RUN pnpm install --frozen-lockfile --filter "./frontend/devops..." --filter "./frontend/packages/*" \
    && cd frontend/devops && pnpm exec vue-tsc --build tsconfig.app.json && pnpm exec vite build

FROM nginxinc/nginx-unprivileged:alpine AS runtime
USER root
RUN apk upgrade --no-cache
USER 101
COPY frontend/devops/nginx.conf /etc/nginx/templates/default.conf.template
COPY --from=build /repo/frontend/devops/dist /usr/share/nginx/html
ENV ERP_DEVOPS_URL=http://devops:8000 NGINX_ENTRYPOINT_LOCAL_RESOLVERS=1
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
    CMD wget -q -O /dev/null http://127.0.0.1:8080/ || exit 1

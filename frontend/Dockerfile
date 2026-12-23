FROM node:22-bookworm-slim
WORKDIR /srv/semantiq
RUN corepack enable && mkdir frontend && chown node:node /srv/semantiq frontend
USER node
COPY --chown=node:node package.json pnpm-workspace.yaml pnpm-lock.yaml ./
COPY --chown=node:node frontend/package.json ./frontend/
RUN pnpm install --frozen-lockfile
COPY --chown=node:node .figma/make/site.json ./.figma/make/
COPY --chown=node:node frontend/ ./frontend/
RUN pnpm build
WORKDIR /srv/semantiq/frontend
EXPOSE 8443
CMD ["node", "node_modules/vite/bin/vite.js", "preview", "--host", "0.0.0.0", "--port", "8443"]

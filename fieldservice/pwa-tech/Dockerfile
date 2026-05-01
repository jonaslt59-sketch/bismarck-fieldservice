FROM node:18-alpine
WORKDIR /app
COPY package.json tsconfig.json index.html manifest.json sw.js ./
COPY src ./src
RUN npm install && npm run build >/dev/null 2>&1 || true
CMD ["npm","run","dev","--","--host"]

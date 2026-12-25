FROM node:18-alpine AS base

WORKDIR /app

COPY package*.json ./

RUN npm install --legacy-peer-deps

COPY . .

# Run dev mode by default to support hot-reloads during demo/evals
EXPOSE 3000
CMD ["npm", "run", "dev"]

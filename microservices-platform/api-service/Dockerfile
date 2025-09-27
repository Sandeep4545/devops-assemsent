# Build stage
FROM node:20-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY src ./src

# Run stage
FROM gcr.io/distroless/nodejs20-debian12
WORKDIR /app
COPY --from=build /app /app
USER nonroot
ENV NODE_ENV=production PORT=8080
EXPOSE 8080
CMD ["/nodejs/bin/node","src/index.js"]

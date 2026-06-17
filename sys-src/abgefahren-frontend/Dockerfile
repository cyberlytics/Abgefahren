# Reference: https://v2.vuejs.org/v2/cookbook/dockerize-vuejs-app.html?redirect=true
FROM node:26-alpine AS build

# make the 'app' folder the current working directory
WORKDIR /app

# copy both 'package.json' and 'package-lock.json' (if available)
COPY package*.json ./

# install project dependencies
RUN npm install

# copy project files and folders to the current working directory (i.e. 'app' folder)
COPY . .

# build app for production with minification
RUN npm run build

FROM nginx:1.31 AS final
COPY --from=build /app/dist /usr/share/nginx/html
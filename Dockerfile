FROM node:22-alpine


WORKDIR /ticketing_system

# dependency files and install packages
COPY python3
RUN npm ci

# application code
COPY


EXPOSE 3000

# commands to run app
CMD ["python -m http.server 3000", ""]

# for frontend 

docker pull aniket20072/portfolio-frontend:1.0.0

# Run container
docker run -d -p 8080:80 aniket20072/portfolio-frontend:1.0.0
# Pull image from Docker Hub
docker pull aniket20072/portfolio-backend:1.0.0

# Run backend container
docker run -d -p 8001:8001 aniket20072/portfolio-backend:1.0.0

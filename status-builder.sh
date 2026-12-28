docker buildx rm status-builder
docker buildx create --name status-builder --driver docker-container --use
docker buildx build -f container/Dockerfile -t status:latest --output type=docker,dest=status.tar .

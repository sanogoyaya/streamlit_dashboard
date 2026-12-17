#!/bin/bash
set -e   

export DOCKER_USER_PATH="sanogoceo/data-apps"
export V_TAG="SYV1"

echo "Building ${DOCKER_USER_PATH}:${V_TAG} ..."
docker build -t "${DOCKER_USER_PATH}:${V_TAG}" .

echo "Pushing ${DOCKER_USER_PATH}:${V_TAG} ..."
docker push "${DOCKER_USER_PATH}:${V_TAG}"

echo "Done: ${DOCKER_USER_PATH}:${V_TAG}"

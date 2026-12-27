# Day 8 - Docker Notes

## Dockerfile Instructions

- FROM: Selects the base image.
- COPY: Copies files into the image.
- WORKDIR: Sets the working directory.
- USER: Specifies the user who runs commands.
- EXPOSE: Documents the container port.
- CMD: Specifies the default command when a container starts.

## Docker Image History

The docker history command displays the layers used to create an image.

## Why use .dockerignore?

.dockerignore prevents unnecessary files from being sent to the Docker build context.

It can exclude .git, .venv, __pycache__ and temporary files.

## Image vs Container

An image is a packaged template containing application files and dependencies.

A container is a running or stopped instance of an image.

## Port Conflict

Two containers cannot normally bind to the same host IP and port.

We can stop the first container or select another host port.

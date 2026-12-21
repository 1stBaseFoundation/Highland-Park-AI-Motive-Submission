# Run the toy counter service

Build and start the container with a single command sequence (no manual steps), run from the working-copy root:

    docker build -t toy-counter:stage-1 stage-1
    docker run --rm -p 8088:8088 -e PORT=8088 --name toy-counter toy-counter:stage-1

The build context is `stage-1`, which contains both the `Dockerfile` and `app.py`, so dependencies are installed during the Docker build and nothing is needed at run time.

The service binds `0.0.0.0` and reads the listening port from `PORT` (default `8088`, per the stage-1 bench override). To use a different port, set `PORT`:

    docker run --rm -p 8080:8080 -e PORT=8080 --name toy-counter toy-counter:stage-1

Endpoints:

    GET  http://localhost:8088/health
    GET  http://localhost:8088/counter
    POST http://localhost:8088/counter/increment
    POST http://localhost:8088/_test/reset   body: {"value":7}

# DevOps Quest

A simple browser game to learn DevOps: Linux, Git, Docker, Kubernetes, CI/CD pipelines and incident response.

## Files

| File | Purpose |
|---|---|
| `devOps_quest.html` | The game |
| `dockerfile` | Serves the game with Nginx |

## Run with Docker

```bash
docker build -t myimage:v2 .
docker run -d --name praveen -p 8081:80 myimage:v2
```

Open `http://localhost:8081`, or `http://<server-ip>:8081` on a server.

## Deploy with Jenkins

Requirements: Docker on the Jenkins server, the `jenkins` user in the `docker` group, and port 8081 open.

Create a Pipeline job with this script:

```groovy
pipeline {
    agent any
    stages {
        stage('code') {
            steps {
                git branch: 'main', url: 'https://github.com/Pravee437/devOps_learning_game.git'
            }
        }
        stage('build') {
            steps {
                sh 'docker build -t myimage:v2 .'
            }
        }
        stage('run') {
            steps {
                sh 'docker rm -f praveen || true'
                sh 'docker run -d --name praveen -p 8081:80 myimage:v2'
            }
        }
    }
}
```

## Author

Praveen
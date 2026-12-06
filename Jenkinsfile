// Jenkinsfile - the CI pipeline for this repository, stored as code.
//
// Mission 5: complete the TODOs. Keep the four stages and their names:
//   Checkout -> Test -> Build Docker Image -> Save Image Info
//
// This file already runs as it is (every TODO stage just prints a message),
// so Jenkins can do its first build before you complete it.

pipeline {
    agent any

    options {
        // We check out the code ourselves in the Checkout stage.
        skipDefaultCheckout(true)
    }

    environment {
        IMAGE_NAME = 'devops-flask-app'
        // TODO (Mission 5): make IMAGE_TAG the full image name with the Jenkins build number,
        // for example devops-flask-app:7
        // Hint: Jenkins gives you BUILD_NUMBER. In Groovy: "${IMAGE_NAME}:${BUILD_NUMBER}"
        IMAGE_TAG = 'TODO'
    }

    stages {
        stage('Checkout') {
            steps {
                // Gets the code of the branch this job is configured to watch.
                checkout scm
            }
        }

        stage('Test') {
            steps {
                // TODO (Mission 5): run the Python tests.
                // - create a virtual environment with python3
                // - install requirements-dev.txt
                // - run pytest -q
                // If one test fails, `sh` returns an error and the pipeline stops here.
                // Hint: several shell lines can go in one block:  sh '''  ...  '''
                echo 'TODO: run the tests'
            }
        }

        stage('Build Docker Image') {
            steps {
                // TODO (Mission 5): build the Docker image from the Dockerfile in this repository,
                // tagged with IMAGE_TAG.
                // Hint: docker build -t <name:tag> .
                echo 'TODO: build the Docker image'
            }
        }

        stage('Save Image Info') {
            steps {
                // TODO (Mission 5):
                // 1. write the exact image name (IMAGE_TAG) into a file named last-image.txt
                // 2. archive last-image.txt so it appears on the build page
                // Hint: look up the archiveArtifacts step.
                echo 'TODO: save and archive last-image.txt'
            }
        }
    }

    post {
        always {
            echo "Build #${env.BUILD_NUMBER} finished with result: ${currentBuild.currentResult}"
        }
    }

    // Optional extension (only if your mentor asks): add a stage that pushes the image
    // to Docker Hub. Store your Docker Hub token in Jenkins Credentials - never in this file.
}

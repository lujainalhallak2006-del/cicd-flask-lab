# My CI/CD Assignment Report

Name:lujain al hallak ____________________

GitHub username: ____________________

Repository URL: ____________________

Use short sentences. Add the answers requested in the assignment.
Keep passwords, tokens, and private keys out of this report.

## Mission 1 - Meet the Starter Project

Commands used:
git clone https://github.com/lujainalhallak2006-del/cicd-flask-lab.git
cd cicd-flask-lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest
python app.py
________________________________________

What happened:

Cloned the forked repository locally, created and activated a Python virtual environment, installed dependencies, verified that all initial pytest tests passed, and ran the Flask web application locally on port 5000.

____________________

What I learned:

How to run automated unit tests with pytest, and start a local Flask server.
____________________

Problem I faced:
non
____________________

How I fixed it:

____________________

What does the Flask application show in your browser?

It displays the  welcome message
____________________

Which files in the repository are related to Jenkins?
jenkins/Dockerfile
jenkinsfile

____________________

Why is the application code intentionally simple?

So the focus remains on learning and building the CI/CD pipeline, testing, and Docker automation rather than debugging complex application logic.
____________________

## Mission 2 - Start Jenkins with Docker

Commands used:
cd jenkins
sudo docker compose up -d --build
sudo docker ps
sudo docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
____________________

What happened:

Built and started the custom Jenkins container in detached mode using Docker Compose, retrieved the initial administrator password from inside the container, unlocked Jenkins in the browser at http://localhost:8080, installed the suggested plugins (including GitHub integration), and ran a test "Hello Pipeline" job.
____________________

What I learned:

How to run Jenkins locally inside a Docker container using docker-compose.yml with persistent volume storage (jenkins_home), unlock it using initialAdminPassword, and execute a basic Declarative Pipeline.
____________________

Problem I faced:
non
____________________

How I fixed it:

____________________

Where can you see the full output of a Jenkins build?

Console Output
____________________

Where can Jenkins store passwords or tokens safely?
Credentials
____________________

What is the difference between a Job and one Build of that Job?
Job: It's the project overall, and the stages that need to be carried out. 
Build: It's all the actual execution of these stages with every change or new operation.
____________________

## Mission 3 - Your First Jenkins Pipeline

Commands used:

____________________

What happened:
Created a new Pipeline job in Jenkins (hello-pipeline), wrote a basic Declarative Pipeline script (pipeline { agent any ... }) directly in the job configuration, saved it, and ran it manually using Build Now.
____________________

What I learned:
he basic syntax and structure of a Jenkins Declarative Pipeline (pipeline, agent, stages, stage, and steps), and how Jenkins visualizes stage progress and logs in the UI.
____________________

Problem I faced:

____________________

How I fixed it:

____________________

What was the build result?

Finished:SUCCESS_
____________________

Which part of the pipeline was the Stage?
stage('Hello') {   }
____________________

## Mission 4 - Work Like a Developer

Commands used:
git switch main
git pull
git switch -c feature/update-app
source .venv/bin/activate
pytest
git add .
git commit -m "Update Flask app and add test"
git push -u origin feature/update-app
____________________

What happened:
Created a new feature branch from main, modified the Flask application and added a corresponding pytest test case, verified locally that all tests passed, pushed the feature branch to GitHub, opened a Pull Request, and merged it cleanly into main.
____________________

What I learned:
How to follow a professional Git feature-branch workflow (branching from main, testing locally before pushing, opening a Pull Request for review, and merging back into main) instead of pushing directly to main.
____________________

Problem I faced:

____________________

How I fixed it:

____________________

## Mission 5 - Complete the Jenkinsfile TODOs

Commands used:
git switch -c feature/first-cicd-change
git add Jenkinsfile
git commit -m "complete Jenkinsfile TODOs"
git push -u origin feature/first-cicd-change
____________________

What happened:
Completed the TODOs in Jenkinsfile (Checkout, Test, Build Docker Image, and Save Image Info with last-image.txt) and pushed the changes to my feature branch.
____________________

What I learned:

How to structure a multi-stage Jenkinsfile and use ${BUILD_NUMBER} to tag Docker images and archive build artifacts.
____________________

Problem I faced:

____________________

How I fixed it:

____________________

## Mission 6 - Connect Jenkins to Your main Branch

Commands used:

____________________

What happened:
Created the devops-flask-ci pipeline job, connected it to my GitHub repo (*/main) via Pipeline script from SCM, enabled Poll SCM (* * * * *), and merged the Pull Request into main.
____________________

What I learned:
How Jenkins reads the Jenkinsfile directly from GitHub and automatically polls main for new commits.
____________________

Problem I faced:

____________________

How I fixed it:

____________________

## Mission 7 - Watch the Automatic Pipeline

Commands used:
sudo docker images devops-flask-app
sudo docker run --rm -p 5000:5000 devops-flask-app:1
____________________

What happened:
Jenkins detected the merge on main via Poll SCM, ran all four stages automatically (Checkout, Test, Build, Save Info), archived last-image.txt, and I verified and ran the created image locally on port 5000.
____________________

What I learned:
How Jenkins automates testing, Docker image building, and artifact archiving on every new commit merged into main.
____________________

Problem I faced:

____________________

How I fixed it:

____________________

Image name in last-image.txt:
devops-flask-app:2
____________________

What event caused Jenkins to start the real pipeline?


Merging the Pull Request into the main branch on GitHub created a new commit, which Jenkins detected via Poll SCM to automatically trigger the real pipeline.
____________________

Why did we not use a GitHub webhook in this local lab?
Because Jenkins is in a Docker container, it is isolated, and therefore GitHub couldn't access it, so we used poll scm.
____________________

Why is the Docker image tag different between Jenkins builds?
To distinguish between each construction and another.
____________________

What did Jenkins automate that you previously did manually?
Jenkins automated pulling the latest modifications from GitHub (git pull), setting up the environment and testing the code (pytest), building a uniquely tagged Docker image (docker build), and saving/archiving the version tag (last-image.txt) to refer back to later.
____________________

## Mission 8 - Broken Pipeline Challenge

Commands used:
git switch main
git pull
git switch -c challenge/failing-test
pytest
git add .
git commit -m "Create failing CI test challenge"
git push -u origin challenge/failing-test
____________________

What happened:
Created the challenge/failing-test branch, intentionally broke a test, pointed the Jenkins job temporarily to */challenge/failing-test, and triggered a build where Test failed and the later stages were skipped.
____________________

What I learned:
How a CI pipeline acts as a safety gate by stopping immediately when tests fail so broken code is never packaged into a Docker image.
____________________

Problem I faced:

____________________

How I fixed it:

____________________

Was a new Docker image created?
No, because when the testing phase failed, he didn’t complete the following stages
____________________

Why did the later stages not run?


Because the stages are executed sequentially, if any stage fails, the rest of the stages will not continue.
____________________

Which stage protected you from building the broken application?
The Test stage
____________________

## Mission 9 - Final CI/CD Challenge

Commands used:

git switch main
git pull
git switch -c feature/student-message
pytest
git add .
git commit -m "Change the Flask home page"
git push -u origin feature/student-message
sudo docker run --rm -p 5000:5000 devops-flask-app:4


____________________

What happened:

Created the feature/student-message branch, updated the Flask home page message and its test, verified pytest locally, pushed and merged the Pull Request into main without manually triggering Jenkins, waited for Poll SCM to build the new image automatically, and verified the updated page in the browser.

____________________

What I learned:

How to run an end-to-end automated CI/CD workflow from a feature branch merge on GitHub to a tested, versioned Docker container running locally.
____________________

Problem I faced:

____________________

How I fixed it:

____________________

## Final Questions

In one sentence, what is CI in this lab?
It's a method for automating the steps we need to repeat with every change.
____________________

In one sentence, what part of this workflow feels like CD?

It's automatically packaging the app inside a Docker image tagged (devops-flask-app:${BUILD_NUMBER}) and saving its tag (last-image.txt) so it becomes a ready-to-run package that can be deployed at any moment.

____________________

If Test fails, why should Build not continue?


Because the pipeline stages depend on each other and to make sure that the version we get works and doesn’t have any problems
____________________

If Jenkins is local, what would need to change before GitHub could send it a real webhook?

Making Jenkins accessible over the public internet with a reachable 
____________________

## Optional Extension - Docker Hub

Commands used:

____________________

What happened:

____________________

What I learned:

____________________

Problem I faced:

____________________

How I fixed it:

____________________

## Screenshots

Save 5-6 useful screenshots in `screenshots/` (not one per command):

- The automatic successful pipeline after a merge to `main`
- `docker images` showing the image created by Jenkins
- The final Flask page running from the Jenkins-built image
- The Test stage failed and the later stages skipped

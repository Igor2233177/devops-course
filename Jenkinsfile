pipeline {
    agent {
        label 'docker-builder'
    }

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                        -t devops-deb-test:${BUILD_NUMBER} \
                        -f jenkins/test/Dockerfile .
                '''
            }
        }

        stage('Run Script') {
            steps {
                sh '''
                    docker run --rm devops-deb-test:${BUILD_NUMBER}
                '''
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed!'
        }

        cleanup {
            sh 'docker image rm devops-deb-test:${BUILD_NUMBER} || true'
        }
    }
}

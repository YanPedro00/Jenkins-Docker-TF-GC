pipeline {
    agent any

    environment {
        PATH = "/Users/yanpedro/.rd/bin:/opt/homebrew/bin:${env.PATH}"
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        stage('Build (container Docker isolado)') {
            steps {
                sh 'docker compose -f docker/docker-compose.build.yml run --rm build'
            }
        }

        stage('Teste (container Docker isolado)') {
            steps {
                sh 'docker compose -f docker/docker-compose.test.yml run --rm test'
            }
        }
    }

    post {
        always {
            sh 'docker compose -f docker/docker-compose.build.yml down --remove-orphans || true'
            sh 'docker compose -f docker/docker-compose.test.yml down --remove-orphans || true'
        }
    }
}

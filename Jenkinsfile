
pipeline {
    agent any

    environment {
        GEMINI_API_KEY = credentials('gemini-api-key')
    }

    stages {

        stage('Git Checkout') {
            steps {
                git 'YOUR_GITHUB_REPOSITORY_URL'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'pip3 install google-genai'
            }
        }

        stage('Generate Jenkins Log') {
            steps {
                sh '''
                cat > jenkins.log << EOF
                Started by Jenkins
                Running Python application
                Build completed successfully
                Finished: SUCCESS
                EOF
                '''
            }
        }

        stage('Gemini AI Analysis') {
            steps {
                sh 'python3 jenkins_analyzer.py'
            }
        }
    }

    post {
        success {
            echo 'Gemini Jenkins Analysis Completed!'
        }

        failure {
            echo 'Jenkins Pipeline Failed!'
        }
    }
}

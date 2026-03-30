pipeline {
    agent any

    stages {
        stage('Run Python Script') {
            steps {
                bat 'python main.py'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying application...'
            }
        }
    }
}


pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Downloading source code from GitHub'

                git branch: 'main',
                    url: 'https://github.com/karthikpalani-786/ai-jenkins-analyzer.git'
            }
        }

        stage('Build and Test') {
            steps {
                echo 'Executing Python application'

                sh '''
                    set +e

                    python3 -m py_compile app.py > build.log 2>&1
                    STATUS=$?

                    if [ $STATUS -eq 0 ]; then
                        python3 app.py >> build.log 2>&1
                        STATUS=$?
                    fi

                    cat build.log
                    exit $STATUS
                '''
            }
        }
    }

    post {
        failure {
            echo 'Build failed! Starting AI analysis.'

            withCredentials([
                string(
                    credentialsId: 'GEMINI_API_KEY',
                    variable: 'GEMINI_API_KEY'
                )
            ]) {
                sh '''
                    set +x
                    python3 analyze_failure.py || true
                '''
            }
        }

        success {
            echo 'Build completed successfully!'
        }
    }
}

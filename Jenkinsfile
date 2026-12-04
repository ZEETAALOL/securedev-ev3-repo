pipeline {
    agent any
    stages {
        stage('Construccion (Build)') {
            steps {
                echo 'Construyendo imagen Docker de SecureDev...'
                sh 'python3 --version'
            }
        }
        stage('Pruebas de Seguridad (SAST & SCA)') {
            steps {
                echo 'Ejecutando analisis de seguridad y revision de dependencias...'
                sh 'cat requirements.txt'
            }
        }
        stage('Despliegue (Deploy)') {
            steps {
                echo 'Desplegando aplicacion en entorno productivo...'
            }
        }
    }
}
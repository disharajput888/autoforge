pipeline {
  agent { dockerfile true }
  stages {
    stage('Selenium regression') {
      steps { sh 'pytest -v --junitxml=artifacts/results.xml' }
    }
  }
  post { always { junit allowEmptyResults: true, testResults: 'artifacts/results.xml'; archiveArtifacts artifacts: 'artifacts/*.png', allowEmptyArchive: true } }
}

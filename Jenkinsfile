// Lab test: run CodeQL in a CloudBees CI build pod and send the SARIF report to CloudBees Unify
// with registerSecurityScan. The code under test is the sample app in this repository.
pipeline {
  agent {
    kubernetes {
      yaml '''
apiVersion: v1
kind: Pod
spec:
  containers:
  - name: codeql
    image: ubuntu:22.04
    command: ["/bin/cat"]
    tty: true
    resources:
      requests:
        cpu: 100m
        memory: 512Mi
      limits:
        cpu: "2"
        memory: 4Gi
'''
    }
  }

  options {
    buildDiscarder(logRotator(numToKeepStr: '20'))
    timeout(time: 40, unit: 'MINUTES')
  }

  environment {
    CODEQL_VERSION = 'codeql-bundle-v2.27.6'
  }

  stages {
    stage('Install CodeQL') {
      steps {
        container('codeql') {
          sh '''
            set -eu
            apt-get update -qq
            DEBIAN_FRONTEND=noninteractive apt-get install -y -qq curl ca-certificates tar gzip python3 python3-pip git >/dev/null
            cd /opt
            curl -fsSL -o codeql.tgz "https://github.com/github/codeql-action/releases/download/${CODEQL_VERSION}/codeql-bundle-linux64.tar.gz"
            tar -xzf codeql.tgz
            rm codeql.tgz
            /opt/codeql/codeql version
          '''
        }
      }
    }

    stage('Create CodeQL database') {
      steps {
        container('codeql') {
          sh '''
            set -eu
            /opt/codeql/codeql database create "$WORKSPACE/codeql-db" --language=python --source-root "$WORKSPACE"
          '''
        }
      }
    }

    stage('Analyze') {
      steps {
        container('codeql') {
          sh '''
            set -eu
            mkdir -p "$WORKSPACE/results"
            /opt/codeql/codeql database analyze "$WORKSPACE/codeql-db" codeql/python-queries:codeql-suites/python-code-scanning.qls \
              --format=sarif-latest --output="$WORKSPACE/results/codeql.sarif"
            ls -l "$WORKSPACE/results"
          '''
        }
      }
    }

    stage('Register security scan in Unify') {
      steps {
        registerSecurityScan(
          artifacts: 'results/*.sarif',
          format: 'sarif',
          scanner: 'CodeQL',
          archive: true
        )
      }
    }
  }
}

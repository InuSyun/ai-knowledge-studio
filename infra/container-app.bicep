param location string
param backendImage string
param environmentId string

resource backend 'Microsoft.App/containerApps@2025-01-01' = {
  name: 'ai-knowledge-studio-api'
  location: location
  properties: {
    managedEnvironmentId: environmentId
    workloadProfileName: 'Consumption'
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
        transport: 'http'
        allowInsecure: false
      }
    }
    template: {
      containers: [
        {
          name: 'backend'
          image: backendImage
          env: [
            {
              name: 'SUMMARY_PROVIDER'
              value: 'mock'
            }
            {
                name: 'CORS_ALLOWED_ORIGIN'
                value: 'https://inusyun.github.io,https://ai-knowledge-studio-frontend-f0d0fufyfjcnb0ag.japaneast-01.azurewebsites.net'
            }
          ]
          resources: {
            cpu: json('0.25')
            memory: '0.5Gi'
          }
        }
      ]
        scale: {
        minReplicas: 0
        maxReplicas: 1
        rules: [
            {
            name: 'http-scaler'
            http: {
                metadata: {
                concurrentRequests: '10'
                }
            }
            }
        ]
        }
    }
  }
}
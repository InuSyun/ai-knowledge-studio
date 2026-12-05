param location string
param backendImage string

resource environment 'Microsoft.App/managedEnvironments@2025-01-01' = {
  name: 'cae-ai-knowledge-studio-demo'
  location: location
  properties: {
    workloadProfiles: [
      {
        name: 'Consumption'
        workloadProfileType: 'Consumption'
      }
    ]
  }
}

resource backend 'Microsoft.App/containerApps@2025-01-01' = {
  name: 'ai-knowledge-studio-api'
  location: location
  properties: {
    managedEnvironmentId: environment.id
    workloadProfileName: 'Consumption'
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
        transport: 'auto'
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
      }
    }
  }
}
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
    appLogsConfiguration: {
        destination: 'none'
    }
  }
}

module containerApp './container-app.bicep' = {
  name: 'container-app'
  params: {
    location: location
    backendImage: backendImage
    environmentId: environment.id
  }
}
targetScope = 'subscription'

resource demoGroup 'Microsoft.Resources/resourceGroups@2025-04-01' = {
  name: 'rg-ai-knowledge-studio-demo'
  location: 'japaneast'
}

module backend './backend.bicep' = {
  name: 'backend-demo'
  scope: demoGroup
  params: {
    location: demoGroup.location
    backendImage: 'ghcr.io/inusyun/ai-knowledge-studio-backend:sha-c2d4d76'
  }
}
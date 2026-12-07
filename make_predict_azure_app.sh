#!/bin/bash

APP_URL="${1:-https://YOUR-AZURE-APP-NAME.azurewebsites.net}"

curl -X POST "${APP_URL}/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "features": [
      0.05, 0.05, 0.05, 0.05, 0.05,
      0.05, 0.05, 0.05, 0.05, 0.05
    ]
  }'

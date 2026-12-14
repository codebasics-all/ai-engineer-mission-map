# Deploy to Azure (App Service for Containers)

Azure topped the Codebasics AI job analysis for cloud, so start here if you are unsure.

1. Create a free Azure account and install the Azure CLI. Run `az login`.
2. Create a resource group: `az group create -n mission4-rg -l centralindia`
3. Create a container registry: `az acr create -n <yourname>acr -g mission4-rg --sku Basic --admin-enabled true`
4. Build and push: `az acr build -r <yourname>acr -t ai-service:v1 .`
5. Create an App Service plan (B1 is enough): `az appservice plan create -n mission4-plan -g mission4-rg --is-linux --sku B1`
6. Create the web app from your image:
   `az webapp create -n <yourname>-ai -g mission4-rg -p mission4-plan -i <yourname>acr.azurecr.io/ai-service:v1`
7. Set the port: `az webapp config appsettings set -n <yourname>-ai -g mission4-rg --settings WEBSITES_PORT=8000`
8. Open `https://<yourname>-ai.azurewebsites.net/health`.
9. Add a deploy job to `.github/workflows/ci.yml` using `azure/login` and `azure/webapps-deploy`, with credentials stored as GitHub secrets.

Delete the resource group when you are done practising: `az group delete -n mission4-rg`. Unused resources still cost money.

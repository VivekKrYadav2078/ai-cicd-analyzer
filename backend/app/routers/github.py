from fastapi import APIRouter
router=APIRouter(
    prefix="/github",
    tags=["Github"]
    )

@router.post
async def github_webhook():
    return {
        "message":"Webhook received"
    }
import os
import httpx
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import RedirectResponse
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

CLIENT_ID = os.environ.get("GITHUB_CLIENT_ID")
CLIENT_SECRET = os.environ.get("GITHUB_CLIENT_SECRET")
# This must perfectly match the callback URL configured in your GitHub OAuth App settings
REDIRECT_URI = "http://localhost:8000/github/auth/callback" 



@router.get("/auth/login")
async def login():
    """
    Step 1: Redirect the user to GitHub's OAuth authorization page.
    We request the 'user:email' and 'repo' scopes here.
    """
    github_auth_url = (
        f"https://github.com/login/oauth/authorize"
        f"?client_id={CLIENT_ID}"
        f"&redirect_uri={REDIRECT_URI}"
        f"&scope=user:email repo"
    )
    return RedirectResponse(url=github_auth_url)


@router.get("/auth/callback")
async def auth_callback(code: str):
    """
    Step 2 & 3: GitHub redirects here with a temporary 'code'.
    We exchange that code for an Access Token, then fetch the user's data.
    """
    if not code:
        raise HTTPException(status_code=400, detail="No authorization code provided")

    # Step 2: Exchange the code for an access token
    token_url = "https://github.com/login/oauth/access_token"
    token_payload = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "code": code,
        "redirect_uri": REDIRECT_URI
    }
    # We ask GitHub to return the token as JSON instead of a form-encoded string
    token_headers = {"Accept": "application/json"}

    async with httpx.AsyncClient() as client:
        token_response = await client.post(token_url, json=token_payload, headers=token_headers)
        token_data = token_response.json()

        access_token = token_data.get("access_token")
        if not access_token:
            # If the code is expired or invalid, GitHub returns an error
            raise HTTPException(status_code=400, detail=token_data.get("error_description", "Failed to retrieve token"))

        # Step 3: Use the access token to fetch user data and repositories
        auth_headers = {
            "Authorization": f"Bearer {access_token}",
            "Accept": "application/vnd.github.v3+json"
        }

        # Fetch basic user profile
        user_response = await client.get("https://api.github.com/user", headers=auth_headers)
        user_data = user_response.json()
        print("ser data is",user_data)


        # Fetch all repositories for the user
        repos_response = await client.get("https://api.github.com/user/repos", headers=auth_headers)
        all_repos = repos_response.json()
        # print(all_repos)

    # Filter the repository data for the frontend
    frontend_repo_list = [
        {
            "id": repo["id"],
            "name": repo["name"],
            "private": repo["private"],
            "url": repo["html_url"]
        }
        for repo in all_repos
    ]

    return {
        "message": "Login successful. Please select your repositories.",
        "user_info": {
            "id": user_data.get("id"),
            "username": user_data.get("login"),
            "email": user_data.get("email")
        },
        "repositories": frontend_repo_list
    }
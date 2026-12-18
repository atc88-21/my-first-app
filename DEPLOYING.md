# Deploy the app on Render

ChatGPT adapted these steps from the [course deployment guide](https://github.com/prof-rossetti/intro-to-python/blob/main/exercises/web-app-2023/deployment/DEPLOYING.md) for this project.

1. Check that the web app changes are on `main` and the GitHub Actions tests passed.
2. Create a Web Service on Render using [this repository](https://github.com/atc88-21/my-first-app) and the `main` branch. Use the repository root and select the Python runtime.
3. Choose the free instance if available. Use the following commands.

   | Setting | Command |
   | --- | --- |
   | Build | `python -m pip install -r requirements.txt` |
   | Start | `gunicorn "web_app:create_app()"` |

4. Set these variables in the service's private environment settings. Keep the values out of Git and screenshots.

   - `ALPHAVANTAGE_API_KEY` needs access to daily adjusted prices and permission for use on a public website.
   - `SECRET_KEY` should be a separate random value that stays the same across restarts. Use Render's generator if available.

5. Deploy and open the public URL in a new browser window. Play one round, then look up IBM. Check that the latest point on the chart agrees with the first row of the table.

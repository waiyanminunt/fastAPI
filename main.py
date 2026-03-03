from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from routers import student, admin
from database import engine, Base

app = FastAPI(title="College Management API", description="AI Supported Support System")

# Register Routers
app.include_router(student.router)
app.include_router(admin.router)

@app.on_event("startup")
async def startup():
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    except Exception as e:
        print(f"WARNING: Could not connect to database at startup: {e}")
        print("The API will continue to run, but database-dependent features will fail.")

@app.get("/", response_class=HTMLResponse)
def read_root():
    return """
    <html>
        <head>
            <title>College Management Backend</title>
            <style>
                body { font-family: sans-serif; text-align: center; padding: 50px; background: #f4f4f9; }
                .container { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); display: inline-block; }
                h1 { color: #2c3e50; }
                p { color: #7f8c8d; }
                .button { display: inline-block; padding: 10px 20px; background: #3498db; color: white; text-decoration: none; border-radius: 5px; margin: 10px; }
                .button:hover { background: #2980b9; }
                .status { color: #27ae60; font-weight: bold; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>College Management API</h1>
                <p class="status">● Backend is Running Successfully</p>
                <p>This is the <b>Backend Support System</b> for your Kotlin mobile apps.</p>
                <hr>
                <p>To see the interactive developer UI and test your endpoints, click below:</p>
                <a href="/docs" class="button">Go to API Documentation (Swagger)</a>
                <br>
                <small>The Student and Admin mobile apps (Kotlin) will connect to these endpoints.</small>
            </div>
        </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
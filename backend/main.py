from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from models import ReportData
from generator import generate_report

app = FastAPI(title="Lab Report Generator API")

# CORS middleware for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/api/generate")
async def generate_report_endpoint(data: ReportData):
    """Generate a lab report document from the provided data."""
    try:
        file_stream = generate_report(data)

        # Use ASCII-safe filename with RFC 5987 encoding for unicode
        from urllib.parse import quote
        filename = f"ZVIT-LR{data.lab_number}-KM.docx"
        filename_utf8 = f"ЗВІТ-ЛР{data.lab_number}-КМ-{data.student_name}.docx"
        encoded_filename = quote(filename_utf8)

        return StreamingResponse(
            file_stream,
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={
                "Content-Disposition": f"attachment; filename={filename}; filename*=UTF-8''{encoded_filename}"
            }
        )
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

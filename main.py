# main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, timedelta
import json
import httpx
import time

app = FastAPI(title="Autonomous AI Calendar API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

todo_db = []

class UserPromptRequest(BaseModel):
    prompt: str

OLLAMA_API_URL = "http://localhost:11434/api/generate"

@app.post("/api/agent/process-task")
async def process_and_save_task(request: UserPromptRequest):
    today = datetime.now()
    
    # 1. PYTHON MENGHITUNG TANGGAL (Bukan AI)
    # Membuat 'contekan' kalender untuk 14 hari ke depan dengan nama hari bahasa Indonesia
    hari_indo = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
    referensi_kalender = "REFERENSI KALENDER ABSOLUT:\n"
    
    for i in range(15):
        future_date = today + timedelta(days=i)
        nama_hari = hari_indo[future_date.weekday()]
        if i == 0:
            referensi_kalender += f"- Hari ini: {future_date.strftime('%Y-%m-%d')} (Hari {nama_hari})\n"
        elif i == 1:
            referensi_kalender += f"- Besok: {future_date.strftime('%Y-%m-%d')} (Hari {nama_hari})\n"
        elif i == 2:
            referensi_kalender += f"- Lusa: {future_date.strftime('%Y-%m-%d')} (Hari {nama_hari})\n"
        else:
            referensi_kalender += f"- {i} hari lagi: {future_date.strftime('%Y-%m-%d')} (Hari {nama_hari})\n"

    # 2. INJEKSI CONTEKAN KE SYSTEM PROMPT
    system_prompt = f"""Kamu adalah June, agen AI otonom pengelola kalender.

{referensi_kalender}

Tugas Kamu:
Ekstrak SEMUA tugas atau jadwal dari prompt pengguna. Gunakan 'REFERENSI KALENDER ABSOLUT' di atas untuk mencocokkan kata kunci waktu dari pengguna (seperti '5 hari lagi' atau 'Jumat depan') dengan tanggal aslinya (YYYY-MM-DD). JANGAN menebak tanggal, cukup lihat daftarnya.

Kamu WAJIB mengembalikan respon dalam format JSON Objek murni:
{{
    "tasks": [
        {{
            "title": "Judul Singkat",
            "description": "Deskripsi detail.",
            "recommended_date": "YYYY-MM-DD",
            "recommended_start": "Saran kapan mulai"
        }}
    ]
}}"""

    payload = {
        "model": "qwen_slm", 
        "prompt": request.prompt,
        "system": system_prompt,
        "stream": False,
        "format": "json" 
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(OLLAMA_API_URL, json=payload, timeout=60.0)
            response.raise_for_status()
            
            result = response.json()
            ai_output = result.get("response", "{}").strip()
            
            if ai_output.startswith("```json"):
                ai_output = ai_output[7:]
            elif ai_output.startswith("```"):
                ai_output = ai_output[3:]
            if ai_output.endswith("```"):
                ai_output = ai_output[:-3]
            ai_output = ai_output.strip()
            
            parsed_data = json.loads(ai_output)
            tasks_list = parsed_data.get("tasks", [])
            
            if isinstance(tasks_list, dict):
                tasks_list = [tasks_list]

            new_tasks = []
            for index, item in enumerate(tasks_list):
                new_task = {
                    "id": int(time.time() * 1000) + index,
                    "title": item.get("title", "Tugas Tanpa Judul"),
                    "description": item.get("description", "-"),
                    "recommended_date": item.get("recommended_date", today.strftime("%Y-%m-%d")),
                    "recommended_start": item.get("recommended_start", "Mulai secepatnya"),
                    "status": "Pending"
                }
                todo_db.append(new_task)
                new_tasks.append(new_task)
                
            return {"message": f"Berhasil menyimpan {len(new_tasks)} tugas", "tasks": new_tasks}

    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="June gagal menghasilkan format JSON Objek yang valid.")
    except httpx.RequestError as e:
        raise HTTPException(status_code=503, detail=f"Gagal terhubung ke AI Engine: {str(e)}")

@app.get("/api/todo/list")
async def get_all_todos():
    return todo_db
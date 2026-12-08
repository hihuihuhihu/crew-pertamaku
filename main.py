"""Crew pertamaku: tim 2 agen CrewAI + Gemini (gratis).

Cara pakai (dari HP, lewat GitHub Codespaces):
1. Buka repo ini di github.com, tekan tombol hijau Code > Codespaces
   > Create codespace on main.
2. Di terminal Codespaces, jalankan: pip install -r requirements.txt
3. Buat file `.env` (salin dari `.env.example`) dan isi GEMINI_API_KEY
   dengan kunci gratis dari Google AI Studio (https://aistudio.google.com).
4. Jalankan: python main.py

JANGAN pernah commit file `.env` ke GitHub — file itu sudah ada di .gitignore.
"""

import os

from crewai import Agent, Crew, LLM, Task

llm = LLM(
    model=os.getenv("MODEL", "gemini/gemini-2.0-flash"),
    api_key=os.getenv("GEMINI_API_KEY"),
)

peneliti = Agent(
    role="Peneliti",
    goal="Cari fakta terbaru tentang topik yang diberikan",
    backstory="Seorang peneliti yang teliti dan selalu cek sumber",
    llm=llm,
)

penulis = Agent(
    role="Penulis",
    goal="Tulis ringkasan yang enak dibaca dari hasil penelitian",
    backstory="Seorang penulis yang pandai menyederhanakan hal rumit",
    llm=llm,
)

tugas_riset = Task(
    description="Riset: apa itu CrewAI dan kenapa ramai dipakai?",
    expected_output="Poin-poin fakta dengan sumber",
    agent=peneliti,
)

tugas_tulis = Task(
    description="Tulis ringkasan 3 paragraf dari hasil riset",
    expected_output="Ringkasan singkat berbahasa Indonesia",
    agent=penulis,
)

tim = Crew(agents=[peneliti, penulis], tasks=[tugas_riset, tugas_tulis])

if __name__ == "__main__":
    print(tim.kickoff())

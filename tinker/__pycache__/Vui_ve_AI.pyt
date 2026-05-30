# ============================================================
# AI FEATURES - STUDENT MANAGEMENT SYSTEM
# File: ai_features.py
# ============================================================

import cv2
import face_recognition
import numpy as np
import sqlite3
from datetime import datetime
import threading
import os
from pathlib import Path
import openai

# ================== CẤU HÌNH ==================
OPENAI_API_KEY = ""  # Thay bằng API key của bạn
FACE_DIR = Path("face_data")
FACE_DIR.mkdir(exist_ok=True)

# ================== 1. CHATBOT AI ==================
class ChatBotAI:
    def __init__(self, api_key=None):
        self.api_key = api_key or OPENAI_API_KEY
        if self.api_key:
            openai.api_key = self.api_key

    def ask(self, question, context=""):
        if not self.api_key:
            return "⚠️ Vui lòng thêm OPENAI_API_KEY vào code."

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Bạn là trợ lý quản lý học sinh."},
                    {"role": "user", "content": f"Dữ liệu: {context}\nCâu hỏi: {question}"}
                ],
                max_tokens=200
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Lỗi: {str(e)}"


# ================== 2. FACE RECOGNITION ==================
class FaceAttendance:
    def __init__(self, db_conn):
        self.conn = db_conn
        self.cur = self.conn.cursor()
        self.encodings = []
        self.faces = []  # (mahs, hoten)
        self.running = False
        self.load_faces()

    def load_faces(self):
        self.encodings = []
        self.faces = []
        self.cur.execute("SELECT maks, hoten, image_path FROM hocsinh WHERE image_path IS NOT NULL")
        for sid, name, path in self.cur.fetchall():
            if os.path.exists(path):
                try:
                    img = face_recognition.load_image_file(path)
                    e = face_recognition.face_encodings(img)
                    if e:
                        self.encodings.append(e[0])
                        self.faces.append((sid, name))
                except Exception as err:
                    print(f"Lỗi ảnh {path}: {err}")

    def capture(self):
        cap = cv2.VideoCapture(0)
        cv2.namedWindow("Camera - S: Chụp | Q: Thoát")

        while True:
            ret, frame = cap.read()
            if not ret:
                break
            cv2.imshow("Camera - S: Chụp | Q: Thoát", frame)

            k = cv2.waitKey(1) & 0xFF
            if k == ord('s'):
                cap.release()
                cv2.destroyAllWindows()
                return frame
            if k == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()
        return None

    def register(self, student_id, student_name):
        frame = self.capture()
        if frame is None:
            return False, "Đã hủy"

        path = FACE_DIR / f"{student_id}_{student_name.replace(' ', '_')}.jpg"
        cv2.imwrite(str(path), frame)
        self.cur.execute("UPDATE hocsinh SET image_path=? WHERE maks=?", (str(path), student_id))
        self.conn.commit()
        self.load_faces()
        return True, str(path)

    def start_attendance(self, callback=None):
        def loop():
            cap = cv2.VideoCapture(0)
            cv2.namedWindow("ĐIỂM DANH - Q: Thoát")
            marked = set()
            today = datetime.now().strftime("%Y-%m-%d")

            while self.running:
                ret, frame = cap.read()
                if not ret:
                    break

                small = cv2.resize(frame, (0,0), fx=0.25, fy=0.25)
                rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

                locs = face_recognition.face_locations(rgb)
                encs = face_recognition.face_encodings(rgb, locs)

                for loc, enc in zip(locs, encs):
                    matches = face_recognition.compare_faces(self.encodings, enc, tolerance=0.6)
                    name = "Unknown"
                    sid = ""

                    if True in matches:
                        dists = face_recognition.face_distance(self.encodings, enc)
                        best = np.argmin(dists)
                        if matches[best]:
                            sid, name = self.faces[best]
                            if (sid, today) not in marked:
                                self.save_attendance(sid, name)
                                marked.add((sid, today))
                                if callback:
                                    callback(f"✅ {name} - {datetime.now().strftime('%H:%M:%S')}")

                    t, r, b, l = [v*4 for v in loc]
                    color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                    cv2.rectangle(frame, (l,t), (r,b), color, 2)
                    cv2.putText(frame, name, (l,t-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

                cv2.imshow("ĐIỂM DANH - Q: Thoát", frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break

            cap.release()
            cv2.destroyAllWindows()
            self.running = False

        self.running = True
        threading.Thread(target=loop, daemon=True).start()

    def stop(self):
        self.running = False

    def save_attendance(self, sid, name):
        now = datetime.now()
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS diemdanh (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT, student_name TEXT,
                date TEXT, time TEXT, status TEXT
            )
        """)
        self.cur.execute(
            "INSERT INTO diemdanh (student_id, student_name, date, time, status) VALUES (?, ?, ?, ?, ?)",
            (sid, name, now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S"), "present")
        )
        self.conn.commit()


# ================== 3. SENTIMENT ANALYSIS ==================
class SentimentAnalyzer:
    def __init__(self):
        self.positive = [
            'tốt', 'hay', 'tuyệt vời', 'xuất sắc', 'giỏi', 'thích',
            'hài lòng', 'good', 'great', 'excellent', 'nhanh',
            'chuyên nghiệp', 'tận tâm', 'nhiệt tình', 'hỗ trợ', 'uy tín'
        ]
        self.negative = [
            'tệ', 'kém', 'dở', 'chán', 'thất vọng', 'bad', 'poor',
            'worst', 'hate', 'lừa đảo', 'chậm', 'hỏng', 'lỗi', 'sai'
        ]

    def analyze(self, text):
        lower = text.lower()
        pos = sum(1 for w in self.positive if w in lower)
        neg = sum(1 for w in self.negative if w in lower)
        total = pos + neg

        if total == 0:
            return "neutral", 0.5, "Trung lập"
        elif pos > neg:
            return "positive", round(pos/total, 2), "Tích cực"
        elif neg > pos:
            return "negative", round(neg/total, 2), "Tiêu cực"
        else:
            return "neutral", 0.5, "Trung lập"

    def batch_analyze(self, texts):
        results = []
        for t in texts:
            sent, conf, label = self.analyze(t)
            results.append({
                'text': t,
                'sentiment': sent,
                'confidence': conf,
                'label': label
            })
        return results


# ================== TEST ==================
if __name__ == "__main__":
    print("=== AI FEATURES DEMO ===\n")

    # Test Chatbot
    print("1. Chatbot AI")
    bot = ChatBotAI()
    reply = bot.ask("Xin chào")
    print(f"   Reply: {reply[:80]}")

    # Test Face
    print("\n2. Face Recognition")
    try:
        conn = sqlite3.connect("quanly_hocsinh.db")
        face = FaceAttendance(conn)
        print(f"   ✓ Loaded {len(face.encodings)} faces")
        conn.close()
    except Exception as e:
        print(f"   ✗ Error: {e}")

    # Test Sentiment
    print("\n3. Sentiment Analysis")
    analyzer = SentimentAnalyzer()
    tests = [
        "Dịch vụ rất tốt, tôi rất hài lòng",
        "Chất lượng kém, không đáng tiền",
        "Bình thường, không có gì đặc biệt"
    ]
    for t in tests:
        sent, conf, label = analyzer.analyze(t)
        print(f"   '{t[:40]}...' -> {label} ({conf})")
# Embedded Linux + IoT Real-time Monitor

**임베디드 리눅스 기말 과제**
채우진 / 2101087 / 군산대학교 임베디드소프트웨어학과

---

## 개요

Docker 컨테이너 기반 실시간 리눅스 시스템 + 가상 IoT 디바이스 모니터링 대시보드.
FastAPI WebSocket으로 1Hz 실시간 푸시, 브라우저에서 60초 슬라이딩 윈도우 차트로 시각화.

## 기술 스택

| 계층 | 기술 |
|------|------|
| 백엔드 | Python 3.11, FastAPI, uvicorn, psutil |
| 실시간 통신 | WebSocket (websockets 13.1) |
| 프론트엔드 | Vanilla JS, Chart.js 4 |
| 컨테이너 | Docker, Docker Compose |

## 아키텍처

```mermaid
flowchart LR
    H[Linux Host<br/>/proc /sys] -->|pid:host| D
    subgraph D[Docker Container]
        P[psutil] --> M[system_monitor.py]
        I[iot_simulator.py]
        M --> S[FastAPI Server]
        I --> S
    end
    S -->|WebSocket 1Hz| W[Web Dashboard<br/>Chart.js]
```

## 주요 기능

- **리눅스 시스템 메트릭 실시간 수집** — CPU / Memory / Disk / Network (psutil, pid:host)
- **가상 IoT 디바이스 4종 시뮬레이션** — 온도(sin파) / 습도(cos파) / 조도 / 모션(랜덤)
- **WebSocket 1Hz 실시간 푸시** — `/ws` 엔드포인트, 자동 재연결
- **웹 대시보드** — 다크 테마, 60초 슬라이딩 윈도우 라인 차트, 반응형 그리드
- **Docker Compose 단일 명령 배포**

## 실행 방법

```bash
git clone https://github.com/woojinChae-0419/embedded-monitor
cd embedded-monitor
docker compose up --build
```

브라우저에서 **http://localhost:8000** 접속

### REST API

| 엔드포인트 | 설명 |
|-----------|------|
| `GET /` | 대시보드 HTML |
| `GET /api/health` | 헬스 체크 |
| `GET /api/snapshot` | 현재 데이터 스냅샷 (JSON) |
| `WS  /ws` | 실시간 1Hz 데이터 스트림 |

## 폴더 구조

```
embedded-monitor/
├── backend/
│   ├── main.py            # FastAPI 앱 + WebSocket 서버
│   ├── system_monitor.py  # psutil 기반 리눅스 메트릭 수집
│   ├── iot_simulator.py   # 가상 IoT 센서 시뮬레이터
│   └── requirements.txt
├── frontend/
│   └── index.html         # 다크 테마 실시간 대시보드
├── Dockerfile
├── docker-compose.yml
└── README.md
```

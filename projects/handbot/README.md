# 🦾 HandBot

> **비전 기반 손 제스처 로봇팔 제어 시뮬레이션**
> 웹캠 하나로 손을 인식하고, 제스처로 시뮬레이션 속 로봇팔을 움직입니다.

```mermaid
flowchart LR
    A[📷 Webcam] --> B[✋ MediaPipe<br/>21 Landmarks]
    B --> C[📐 정규화]
    C --> D[🧠 MLP<br/>제스처 분류]
    B --> E[🎯 손 위치·자세]
    D --> F[🕹️ 명령 매핑]
    E --> F
    F --> G[🤖 PyBullet<br/>로봇팔 IK 제어]
```

## 🗺️ 단계
| 단계 | 목표 | 상태 |
|:---:|---|:---:|
| 1 | 웹캠 + MediaPipe 손 랜드마크 시각화 | ⬜ |
| 2 | 제스처 데이터 수집 (CSV) | ⬜ |
| 3 | MLP 학습 · 평가 (혼동행렬) | ⬜ |
| 4 | 실시간 제스처 분류 + 핀치 인식 | ⬜ |
| 5 | PyBullet 로봇팔 IK 제어 | ⬜ |
| 6 | 제스처 → 로봇팔 연동 데모 | ⬜ |

## 🛠️ Tech
Python · OpenCV · MediaPipe · PyTorch · PyBullet

## 📁 구조 (예정)
```
handbot/
├── hand_utils.py     # 랜드마크 검출 · 정규화 · 모델
├── collect.py        # 제스처 데이터 수집
├── train.py          # MLP 학습 · 평가
├── realtime.py       # 실시간 분류
└── sim/              # PyBullet 로봇팔
```

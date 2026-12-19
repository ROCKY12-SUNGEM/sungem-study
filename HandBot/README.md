# SUNGEM HandBot — Day 1 MVP

웹캠 손 관절 21개 추적 → 손동작 분류 → PyBullet Franka Panda 제어.

## 0. 환경 준비

Python 3.11 전용 가상환경 권장 (기존 ROKEY Python 3.13 환경과 분리).  
MediaPipe 0.10.21의 Gesture Recognizer Tasks API를 사용하며 해당 버전은 Intel/Apple Silicon macOS용 Python 3.11 배포판을 제공한다. PyBullet 3.2.7은 macOS용 공식 wheel이 없어 pip에서 소스 빌드할 수 있다. Mac에서는 필요 시 Xcode Command Line Tools를 설치한다 (`xcode-select --install`). 설치 시간이 오래 걸리거나 실패하면 오류 로그를 확인한다.

```bash
conda create -n handbot python=3.11 -y
conda activate handbot
python -m pip install --upgrade pip setuptools wheel
python -m pip install numpy 'mediapipe==0.10.21' 'opencv-contrib-python==4.11.0.86' 'numpy<2'
python download_model.py
```

OpenCV 패키지는 중복 설치하지 않는다. 모델 다운로드는 공식 MediaPipe 모델 저장소를 사용하며 네트워크 연결이 필요하다. Mac 시스템 설정에서 사용하는 터미널에 카메라 권한을 부여해야 할 수 있다.

## 1. 손 인식 + 제스처 테스트

```bash
python main.py --mode vision
```

웹캠에서 손 관절 번호, Model(내장 모델 분류 및 점수), Raw(최종 후보), Control(안정화 이후), FPS를 확인한다. 손 한 개만 인식한다. Q 또는 Esc로 종료한다.

| Gesture | 입력 | Full 모드 |
|---|---|---|
| OPEN | 네 손가락 펴기 (엄지 상태 무관) | 팔 이동 + 그리퍼 열기 |
| FIST | 주먹 | 마지막 목표·그리퍼 유지 |
| POINT | 검지만 펴기 | 팔 이동, 그리퍼 상태 유지 |
| V_SIGN | 검지·중지 펴기 | 홈 위치로 이동 + 그리퍼 열기 |
| UNKNOWN / NO_HAND | 불명확 또는 손 미감지 | 마지막 목표·그리퍼 유지 |

OPEN/FIST/POINT/V_SIGN은 사전 학습된 Gesture Recognizer를 사용한다. PINCH는 제거했으며 현재 통합 실행에서 그리퍼는 열린 상태로 유지된다. 4 프레임 연속 같은 입력일 때 이동 명령이 실행된다. 실제 영상에 따라 config/settings.py 임계값을 조정해야 한다. 이전 hand_landmarker.task는 사용하지 않는다.

## 2. 시뮬레이터 단독 테스트

```bash
python -m pip install pybullet==3.2.7
python main.py --mode sim
```

Panda 로봇팔이 정해진 세 위치로 이동한 뒤 종료된다. Mac에서 설치 실패 시 컴파일러 및 Python/CPU 아키텍처를 먼저 확인한다.

## 3. 통합 실행

```bash
python main.py --mode full
```

웹캠 창과 PyBullet 창이 나타난다. 손바닥 중심의 화면 좌우/상하가 로봇 Y/Z 목표 위치로 변환된다. X는 0.45m에 고정한다. 속도·작업 범위의 기초 제한 대신 목표를 EMA로 평활화하고 좌표를 제한한다. 실제 하드웨어 안전 제어는 구현하지 않았다. 손을 놓거나 주먹을 쥐면 마지막 명령을 유지하며, 움직이던 로봇은 기존 목표에 도달할 수 있다.

종료: 카메라 창에서 Q/ESC.

## 4. 테스트

```bash
python -m unittest discover -s tests -v
```

실제 웹캠 없이 제스처·좌표 변환·정지 로직을 검증한다. PyBullet이 설치된 경우 DIRECT 연결에서 IK 목표 도달 테스트도 수행한다. 현재 전달본은 모의 모델 결과를 이용한 로직 테스트 및 문법 검사만 실행했으며, 실제 카메라/PyBullet GUI는 검증하지 못했다.

## 구조

`config/`: 파라미터, `src/vision/`: 영상 인식, `src/control/`: 제어,
`src/simulation/`: 물리 엔진, `src/ui/`: 시각화, `tests/`: 단위 테스트, `docs/`: 명세.

Mac에서 V_SIGN 시 풍선이 뜨면 카메라 사용 중 상단 비디오 메뉴의 반응(Reactions)을 끈다. 이는 macOS의 별도 효과다.

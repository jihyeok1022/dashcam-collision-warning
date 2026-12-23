<div align="center">
 
# 🚗 dashcam-collision-warning
 
**블랙박스 카메라 한 대로, 충돌 위험을 몇 초 먼저 알아차리기**
 
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-CUDA-EE4C2C?logo=pytorch&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20progress-yellow)
 
</div>
 
---
 
## 개요
 
대부분의 충돌 경고 시스템은 레이더, 라이다, 스테레오 카메라 같은 비싼 센서를 쓴다.
이 프로젝트는 이미 많은 차에 달려 있는 **단안 블랙박스 카메라 하나만으로** 주변 차량의 접근을 분석하고,
충돌 위험을 미리 예측할 수 있는지 확인한다.
 
## 파이프라인
 
```mermaid
flowchart LR
    A[🎥 블랙박스 영상] --> B[차량 탐지<br/>YOLO]
    B --> C[추적<br/>칼만 필터 · ByteTrack]
    C --> D[거리 추정<br/>단안 깊이]
    D --> E[위험 판단<br/>상대 속도 · TTC]
    E --> F[⚠️ 경고]
```
 
| 단계 | 하는 일 |
|---|---|
| 탐지 | 프레임마다 주변 차량의 위치(바운딩 박스)를 찾는다 |
| 추적 | 같은 차량을 프레임 사이에서 이어 붙인다 |
| 거리 추정 | 카메라 한 대로 차량까지의 거리를 추정한다 |
| 위험 판단 | 상대 속도와 충돌까지 남은 시간(TTC)으로 위험도를 계산한다 |
 
## 연구 질문
 
> 물리적으로 계산한 객체별 TTC를 위험 예측의 명시적인 입력으로 넣으면,
> 경고가 더 일찍, 더 해석 가능하게 나올까?
 
비교 실험으로 이 질문에 답하는 것이 최종 목표다.
 
## 로드맵
 
| 주차 | 내용 | 상태 |
|:---:|---|:---:|
| 1 | Python · NumPy · Git, 바운딩 박스 / IoU 기초 | 🟡 진행 중 |
| 2 | C++ · OpenCV, 영상 프레임 처리 | ⬜ |
| 3 | 선형대수 · 카메라 기하 | ⬜ |
| 4 | 머신러닝 · PyTorch · CNN | ⬜ |
| 5 | YOLO 차량 탐지 | ⬜ |
| 6 | 칼만 필터 · ByteTrack 추적 | ⬜ |
| 7 | 단안 깊이 추정 · 카메라 보정 | ⬜ |
| 8 | 상대 속도 · TTC · 궤적 · 위험도 | ⬜ |
| 9 | 전체 통합 · 비교 실험 | ⬜ |
| 10 | 결과 분석 · 보고서 · 시연 영상 | ⬜ |
 
**지금까지 한 것**
- [x] `BBox` 데이터 클래스 (값 검사 포함)
- [x] IoU 계산 (`iou_single`, `iou_matrix`)
- [x] NumPy 벡터화 IoU (`iou_matrix_np`)
- [x] pytest 테스트 13개 통과
 
**IoU 속도 비교** (박스 500 × 500개)
 
| 방식 | 시간 |
|---|---:|
| for문 (`iou_matrix`) | 239.3 ms |
| NumPy (`iou_matrix_np`) | 5.0 ms (약 48배 빠름) |
 
## 폴더 구조
 
```
dashcam-collision-warning/
├── src/
│   ├── bbox.py            # BBox 클래스
│   └── geometry/
│       └── boxes.py       # IoU 계산
├── tests/
│   ├── test_bbox.py
│   └── test_boxes.py
├── bench_iou.py           # IoU 속도 비교
└── README.md
```
 
## 실행
 
```bash
git clone https://github.com/jihyeok1022/dashcam-collision-warning.git
cd dashcam-collision-warning
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install numpy pytest
python -m pytest
python bench_iou.py
```
 
## 데모 · 결과
 
아직 없음. 파이프라인이 완성되면 시연 영상과 비교 실험 결과를 여기에 올린다.
 
---
 
<div align="center">
<sub>2026.12 ~ 2027.02 · 겨울방학 개인 프로젝트</sub>
</div>
 
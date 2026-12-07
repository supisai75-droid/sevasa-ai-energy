# SEVASA AI ENERGY — AX 멀티에이전트 프로토타입

세바사 IR 자료에 제시된 AI 피크전력 예측, 가변전력 제어(IPCS), 건물 부하관리, EV 충전, DR/VPP 연계 사업영역을 참고해 구성한 수업 과제용 프로토타입입니다.

## 1. 실행 환경
- Python 3.10 이상 권장
- 인터넷 연결은 최초 패키지 설치 시에만 필요

## 2. 실행 방법
```bash
# 1) 압축 해제 후 프로젝트 폴더로 이동
cd sevasa_ax_submission

# 2) 가상환경 생성(선택)
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS/Linux
source .venv/bin/activate

# 3) 패키지 설치
pip install -r requirements.txt

# 4) 앱 실행
streamlit run app.py
```
브라우저에서 표시되는 주소(보통 http://localhost:8501)로 접속합니다.

## 3. 시스템 구성
- CEO Agent: 사용자 요청 구조화 및 에이전트 실행 조율
- Forecast Agent: 시간대별 기본부하+EV 수요 합산 및 피크 확인
- Optimization Agent: 피크 기준 초과 여부와 잔여 전력 여유 계산
- EV Charging Agent: 저부하 시간대 우선 충전량 배분
- DR/VPP Agent: 가정 감축량·보상액 시나리오 계산
- Report Agent: Markdown 운영 분석 보고서 생성

## 4. 입력 데이터
`data/sample_power_data.csv`는 실행 확인을 위한 가상 데이터입니다. 실제 건물의 시간대별 데이터로 교체해 테스트할 수 있습니다. 컬럼은 `hour`, `base_load_kw`, `ev_demand_kw`입니다.

## 5. 중요한 한계
이 프로젝트는 과제용 의사결정 지원 시뮬레이터입니다. 입력 샘플에 대한 통계 계산 및 규칙 기반 에이전트 협업을 수행합니다. 실제 세바사의 내부 시스템·운영 데이터·설비에 연결되어 있지 않으며, 실제 설비 제어, 실시간 계량, KPX/한전 연계, 실제 DR 정산을 수행하지 않습니다. 화면의 모든 수치와 DR 보상액은 입력 데이터 및 가정값에 따른 시뮬레이션 결과입니다.

## 6. 기업 자료 근거
구상도는 사용자가 제공한 세바사 IR 발표자료의 사업 설명을 과제 목적에 맞게 재구성했습니다. 원본에 없는 신규 AI 에이전트와 자동 보고 기능은 본 과제의 AX 제안입니다. 원본 IR의 시장규모·실적·예측 정확도 등 수치는 별도 검증 없이 본 프로토타입의 성능 주장으로 사용하지 않았습니다.

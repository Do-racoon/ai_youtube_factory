# 무엇을 쓸 것인가 (2026-12-08 기준)

AI 영상 도구는 몇 달 단위로 바뀐다. 아래는 조사 시점의 비교 글들을 종합한 것이며,
**버전·가격·상업 이용 조건은 결제 전에 각 공식 사이트에서 다시 확인한다.**

## 결론: 실제 제작자들이 쓰는 조합 (2026-12-08 조사, 이 문서의 최우선 기준)

여러 제작 튜토리얼과 업계 보도를 비교하면 개인 제작자의 작업 방식은 거의 하나로 모인다.

```
① 대본·샷 나누기: Claude 같은 LLM
② 캐릭터 시트·장소 이미지: Nano Banana 2/Pro 또는 GPT Image 2
③ 샷 생성: Seedance 2.5 (또는 Kling 3.0/4.0) — 매 샷마다 확정된 캐릭터 시트를 다시 첨부
④ 목소리: 모델 내장 대사 + 립싱크, 부족하면 ElevenLabs(한국어는 타입캐스트도 비교)
⑤ 편집: CapCut — 컷 연결, 자동 자막(대부분 소리 끄고 봄), 필름 그레인
```

- **영상 모델은 Seedance가 대세.** 중국 제작사들은 효율과 비용, 배우기 쉬움 때문에 Seedance를 가장 많이 쓴다. 2.5는 한 번에 30초, 샷 안에서 두 인물이 대화하며 입 모양까지 맞춘다.
- **가장 효율적인 한 곳: Dreamina (CapCut의 AI 플랫폼).** Seedance 2.5와 Veo 3.1을 함께 쓰고, 대본을 시리즈로 바꾸는 Drama Studio가 있으며, 편집은 같은 회사 CapCut으로 이어진다. 도구를 오가는 시간이 가장 적다.
- **대안 한 곳: Higgsfield.** 숏드라마 스튜디오 + Seedance 2.5·Kling 4.0, Claude와 연결 가능.
- **국내: 비글루 스튜디오(베타).** 숏드라마 앱 비글루가 직접 만든 제작 플랫폼. 비글루는 AI 숏드라마를 만들며 단계마다 외부 도구를 최대 15개씩 써야 했던 비효율 때문에 이걸 만들었다. 비글루 공모전·배포와 연결될 수 있어 지켜볼 가치가 있다.

**우리 결정 (테스트 전 가설):** Dreamina에서 Nano Banana 계열 이미지 + Seedance 2.5로 1화 테스트 컷을 만든다. 한국어 대사 품질이 모자라면 대사만 타입캐스트/ElevenLabs로 만들어 립싱크한다. 결과가 좋으면 그대로 가고, 반복 작업이 늘어나면 아래 API 공장으로 옮긴다.

## 예산 (Dreamina + Seedance 기준, 2026-12-08 추정)

### 단가 근거 (미국 가격 기준, 한국 결제 가격은 가입 시 확인)

- Dreamina 요금제: Basic $15/월(1,575 크레딧), Standard $36, Advanced $79부터, Ultra $520.
- 720p 크레딧 소모: Seedance 2.5 초당 37, Seedance 2.0 초당 17, 2.0 Fast 초당 8.
- 실제 초당 단가(Seedance 2.5): Basic 약 $0.36, Standard 약 $0.28, Advanced 약 $0.20, Ultra 약 $0.17. 큰 요금제일수록 싸다.
- 무료 플랜은 워터마크가 붙고 상업 이용이 안 된다. 수익화하려면 유료 플랜이 필요하다.

### 한국 계정에서 직접 확인한 것 (2026-12-11, Dreamina 웹)

- 새 무료 계정의 크레딧 잔액: **0**. 가입 첫날에는 매일 주는 무료 크레딧이 보이지 않았다. 다음 날 다시 확인할 것.
- 원화 가격: Basic 연 ₩239,000(월 ₩19,917 상당), 월 1,575 크레딧, Seedance 2.5 720p 초당 약 ₩468. Standard 연 ₩580,000(월 ₩48,334 상당), 월 3,885 크레딧, Seedance 2.5 초당 약 ₩361.
- 요금표에 Seedance 2.5·2.0은 "구독자 전용 모델"로 표시된다.
- Dreamina CLI: Claude Code에 연결해 대화로 생성할 수 있지만 비공개 베타이며 고급(Advanced) 구독자 전용.

### 1화 비용

- 완성본 85초, 버리는 분량 포함 3~4배 생성 → 약 300초.
- 전부 Seedance 2.5 (Advanced 기준): 약 $60.
- **절약형:** 대사·감정 클로즈업(약 40%)만 2.5, 나머지 이동·풍경 컷은 2.0 → 약 **$40**.

### 단계별 예산 (1달러 = 약 1,400원 가정)

| 단계 | 내용 | 월 비용 |
| --- | --- | --- |
| ① 테스트 (첫 달) | Dreamina Standard + 목소리 무료 체험으로 캐릭터 시트와 1화 일부 장면 | 약 $36~50 (5~7만 원) |
| ② 본 제작 | 주 1화 = 월 4화. 영상 $160~240 + 목소리(타입캐스트 Pro 39,000원 또는 ElevenLabs $22) + 음악·편집 소액 | 약 $200~300 (28~42만 원) |
| 시즌 1 합계 | 16화 영상 $650~1,000 + 부대비용 | 약 **100~160만 원** |

- 1화 테스트 실비를 보고 다시 계산한다. 다시 생성하는 횟수가 예산을 가장 크게 흔든다.

## 제작 순서와 단계별 도구 (초기 조사, 위 결론이 우선)

| 단계 | 하는 일 | 1순위 | 대안 |
| --- | --- | --- | --- |
| 1. 기획·각본 | 시리즈 바이블, 화별 대본, 샷 리스트 | Claude (이 저장소에서 md로 관리) | — |
| 2. 캐릭터·화풍 고정 | 캐릭터 시트(정면·측면·표정), 배경 키아트 | Nano Banana (Google) | GPT-Image-2, Midjourney, Recraft |
| 3. 영상 생성 | 샷별 이미지→영상 | Kling 3.0 | Seedance 2.x, Veo 3.1, Runway Gen-4.5 |
| 4. 목소리 | 캐릭터별 고정 음성, 내레이션 | ElevenLabs | 영상 모델의 내장 음성 |
| 5. 립싱크 | 음성에 입 모양 맞추기 | Kling 립싱크 | Veo 3.1 내장 대사 |
| 6. 음악·효과음 | 배경음악, 효과음 | Suno (음악), ElevenLabs (효과음) | 유튜브 오디오 보관함 |
| 7. 편집·자막 | 컷 편집, 자막, 색 보정, 세로/가로 출력 | CapCut | DaVinci Resolve (무료판) |
| 8. 썸네일 | 썸네일 이미지 | 2단계와 같은 이미지 모델 | — |

## 실사형 숏드라마 기준 조정 (2026-12-08)

실사형 인물이 한국어로 대화하는 장면이 중심이므로 역할을 이렇게 나눈다.

| 장면 | 모델 | 이유 |
| --- | --- | --- |
| 대화 장면 (얼굴 클로즈업, 대사) | Veo 3.1 | 사실적인 인물과 내장 음성·대사가 강점 |
| 동작·이동·다인 장면 | Kling 3.0 | 인물 동작, 긴 클립, 가격 |
| 부분 수정 | Runway (Aleph) | 잘못 나온 손·소품 등 일부만 고치기 |

- 두 모델을 섞으므로 "한 시리즈 한 모델" 규칙은 **역할별로 한 모델**로 적용한다 (대화 컷은 항상 Veo, 동작 컷은 항상 Kling).
- 한국어 대사와 입 모양이 맞는지가 가장 큰 위험이다. 테스트 컷에서 Veo 내장 한국어 음성과 ElevenLabs 음성 + Kling 립싱크를 비교해 하나로 정한다.
- 자막: CapCut 자동 자막으로 한국어 SRT를 만들고 사람이 검수한 뒤, 영어 등 번역 자막은 Claude로 번역해 다시 검수한다.

## API로 자동화하기 (2026-12-08 조사)

저장소 이름대로 "공장"을 만든다면, 사람이 할 일은 대본·검수·업로드만 남기고 나머지를 API로 연결한다.

### 파이프라인

```
대본(md) ─→ 샷 리스트(JSON) ─→ ① 이미지 API: 샷별 첫 프레임 (캐릭터 시트를 레퍼런스로)
                              ─→ ② 영상 API: 첫 프레임 → 3~8초 클립
                              ─→ ③ 음성 API: 캐릭터별 대사 음성
                              ─→ ④ 합치기: FFmpeg로 컷 연결·음성·효과음·자막
                              ─→ ⑤ 사람 검수 → 유튜브 업로드
```

### 단계별 추천

| 단계 | 추천 | 이유 | 대안 |
| --- | --- | --- | --- |
| 모델 통합 창구 | **fal.ai** | 키 하나로 Kling 3, Seedance 2, Veo 3.1, 이미지 모델, ElevenLabs까지 같은 방식으로 호출. 쓴 만큼만 결제 | ModelsLab, Replicate |
| 이미지 (캐릭터 시트·첫 프레임) | Nano Banana 계열 (fal 또는 Gemini API) | 레퍼런스 이미지로 같은 인물 유지 | GPT-Image-2 (OpenAI API) |
| 영상 — 동작 컷 | Kling 3.0 | 공식 REST API 있음 (kling.ai/dev). 1080p+음성 기준 초당 약 $0.15 | Seedance 2.0 (fal, BytePlus) |
| 영상 — 대사 클로즈업 | Veo 3.1 | 입 모양과 대사가 강점. 초당 $0.40(Fast는 $0.10~0.12) | Kling 립싱크 |
| 음성 | ElevenLabs API | 캐릭터별 voice ID 고정, v3 모델이 감정 표현 강함. 1,000자당 약 $0.08~0.10 | — |
| 자막 | ElevenLabs Scribe 또는 Whisper | 음성에서 한국어 SRT 자동 생성 후 사람이 검수 | CapCut 자동 자막 |
| 합치기 | FFmpeg (스크립트) | 무료, 자동화 가능. 세밀한 편집이 필요하면 CapCut에서 마무리 | Remotion |
| 업로드 | 처음에는 직접 업로드 | 합성 콘텐츠 표시를 매번 직접 확인하기 위해. 안정되면 YouTube Data API 검토 | — |

### 주의할 점

- **Veo 3.1:** Gemini API의 프리뷰 버전은 2026-10-22에 종료됐다. 지금은 Google Cloud(Vertex AI)나 fal 같은 중개 서비스로 쓴다.
- **Sora:** 2026-09-24에 API까지 종료. 쓰지 않는다.
- **중개 서비스는 원가보다 비싸다.** 처음에는 fal로 여러 모델을 비교하고, 주력 모델이 정해지면 그 회사 공식 API로 옮겨 단가를 낮춘다.
- **API 키는 저장소에 올리지 않는다.** `.env` 파일에 두고 `.gitignore`로 제외한다.

### 비용 감 잡기 (1화 85초 기준, 추정)

- 버려지는 생성분까지 포함해 완성본의 3~4배, 약 250~350초를 생성한다고 가정.
- 전부 Kling(초당 약 $0.15)이면 화당 약 $40~55. 대사 컷 30%를 Veo(초당 $0.40)로 하면 약 $65~90.
- 음성·이미지 비용은 영상에 비해 작다 (화당 몇 달러).
- 시즌 1(16화)은 대략 **$650~1,500**. 가격은 자주 바뀌므로 테스트 컷 실제 비용으로 다시 계산한다.

## 다른 선택지 (2026-12-08 추가 조사)

### A. 숏드라마 올인원 스튜디오 (코딩 없이)

대본을 넣으면 화 나누기, 배역·장소·소품 설정, 영상 생성까지 한 화면에서 한다. 1화 테스트를 가장 빨리 해 볼 수 있는 길.

| 도구 | 특징 | 비고 |
| --- | --- | --- |
| Higgsfield Short Drama Studio | 대본 → 화 분할 → 배역 → 화별 영상. 시리즈 전체에서 같은 배역 유지. 내부에서 Veo·Kling·Seedance를 씀. Claude와 MCP로 연결 가능 | $14 / 4,000 크레딧부터. 데스크톱 전용 |
| ImagineArt Drama Studio | 세로 다화 시리즈 프로젝트, 캐릭터별 외형과 AI 목소리 지정 | 영상 생성은 유료 플랜 필요 |
| LTX Studio | 스토리보드 → 생성 → 편집을 한 작업 공간에서 | 스토리보드가 강점 |

- 장점: 빠르다. 캐릭터 일관성을 도구가 관리한다.
- 단점: 세밀한 제어가 API보다 약하고, 도구 안에 작업이 묶인다. 각 회사가 쓴 비교 글은 자기 제품을 1위로 놓으니 직접 써 보고 판단한다.

### B. 영상 모델 대안

| 모델 | 특징 | 비고 |
| --- | --- | --- |
| Seedance 2.5 (ByteDance) | 한 번에 30초 생성, 레퍼런스 최대 50개(인물·의상·장소·조명)로 캐릭터 고정 | BytePlus ModelArk API. 샷 리스트를 그대로 따르지 않고 컷을 합치는 경향 |
| Kling 4.0 | 30초 네이티브 생성 지원 | 3.0과 기능 차이 확인 필요 |

### C. 한국어 목소리 대안

ElevenLabs는 다국어 품질이 좋지만, 한국어 감정 연기만 놓고 보면 국내 서비스도 비교한다.

| 서비스 | 특징 |
| --- | --- |
| 타입캐스트 (Typecast) | 한국어 캐릭터 목소리가 많고, 감정 프리셋(기쁨·슬픔·화남·속삭임 등)과 문맥 기반 감정 자동 표현. REST API |
| 수퍼톤 (Supertone) | 한 목소리로 한국어·영어·일본어를 같은 톤으로 낼 수 있어 다국어 더빙에 유리 |
| 네이버 CLOVA Voice | 한국어 감정 적용 지원 |

1화 대사 몇 줄을 세 서비스와 ElevenLabs로 만들어 들어 보고 하나로 정한다. 세라핀처럼 차갑게 말하다 흔들리는 연기가 기준이다.

## 영상 생성 사이트 재비교 (2026-12-18)

키프레임(이미지)을 영상으로 만드는 단계(image-to-video, 이미지를 첫 화면으로 움직이게 하기)만 비교했다. 기준: 반실사 2.5D 캐릭터 얼굴 유지, 세로 9:16, 비용, 지금 바로 쓸 수 있는지.

| 사이트 (모델) | 순위 (이미지→영상, 블라인드 투표) | 무료 | 유료 시작 | 메모 |
| --- | --- | --- | --- | --- |
| Google Flow (Gemini Omni Flash, Veo 3.1) | Arena 2위권, Omni Flash가 오디오 없는 부문 상위 | 매일 50크레딧, Omni Flash·Veo 3.1·Frames to Video·Characters 포함 | Google AI Plus 월 $4.99 (월 200크레딧) | 무료로 최상위 모델. 크레딧당 영상 수는 직접 확인 필요. 구글 로그인 필요 |
| Kling (4.0 / 4.5 Preview) | Arena 3위 (Kling 4.0) | 가입 66크레딧 (소진) | Standard 월 $10, 660크레딧 | 이미 테스트 완료, 얼굴 유지 좋음. 480p 초안 20크레딧 |
| PixVerse (V7) | Artificial Analysis 공동 1위권 (2026-12) | 가입 90 + 매일 60크레딧 (워터마크) | Standard 월 $10 (연간 $8) | 애니메·캐릭터 스타일에 강하다는 평가 |
| Hailuo (MiniMax H3) | Arena 4위, AA 11위 | 있음 | - | 캐릭터 시트 기준 얼굴·의상 유지가 강점이라는 평가 |
| Dreamina (Seedance 2.5) | Arena 5위, AA 4위 | 한국 계정 0 | 연 ₩239,000 | 품질 좋지만 가장 비쌈 (API $34/분) |
| Meta Muse Video 2 | Arena 1위 | - | - | 아직 공개 전(미리보기). 사용 불가 |

**시험 결과 (2026-12-18):** Google Flow 무료(Gemini Omni 1.2 Flash, 720p 5초 = 15크레딧, 하루 50크레딧이라 하루 3개)로 1화 컷 2개를 만들었다. 얼굴 유지·선명도·움직임 모두 Kling 480p 초안보다 낫고 생성도 1분 안팎. 빠른 손동작(낚아채기)은 약함. → **Flow를 주력으로 채택 추천.** 하루 3개가 부족하면 Google AI Plus(월 $4.99, 월 200크레딧 추가 ≈ 13개)를 먼저 검토한다.

**결론 (가설, 시험 전):** ① Google Flow 무료로 같은 키프레임을 먼저 시험 → ② 얼굴 유지·움직임이 Kling보다 낫거나 비슷하면 Flow(무료/월 $4.99) 주력, 아니면 Kling Standard 월 $10. ③ PixVerse 무료 크레딧으로 애니메 느낌 비교. 한 시리즈 한 모델 규칙에 따라 1화 테스트 후 하나로 고정한다.

## 영상 모델 선택 근거

| 모델 | 강점 | 약점 | 우리 용도 |
| --- | --- | --- | --- |
| Kling 3.0 (Kuaishou) | 양식화된 스토리텔링과 인물 동작, 가격 대비 품질, 15초 클립, 립싱크, 무료 체험 | 4.0이 막 나와 기능 지원이 버전마다 다름 | **기본 모델** |
| Seedance 2.x (ByteDance) | 여러 장의 레퍼런스로 제어, 멀티샷 이야기, 벤치마크 상위 | 지역별 접근 경로 확인 필요 | 다인 장면, 캐릭터가 많은 화 |
| Veo 3.1 (Google) | 화질과 내장 음성·대사 | 1회 8초, 단가가 높음 | 대사가 중요한 핵심 컷 |
| Runway Gen-4.5 | 편집 제어, 기존 영상 수정(Aleph) | 크레딧 소모가 큼 | 잘못 나온 컷의 부분 수정 |
| Sora (OpenAI) | — | 2026년 9월 서비스 종료 | 사용하지 않음 |

## 최소 구성으로 시작하기

처음에는 세 가지만 결제하고 테스트 컷(30~90초)을 만든 뒤 늘린다.

1. 이미지 모델 1개 — 캐릭터 시트용
2. 영상 모델 1개 — Kling 3.0
3. 음성 1개 — ElevenLabs

편집은 CapCut 또는 DaVinci Resolve 무료판으로 충분하다.

## 한 시리즈 한 모델 규칙

- 시리즈 하나에는 이미지 모델 1개, 영상 모델 1개를 고정한다. 모델을 섞으면 화마다 색과 화풍을 다시 맞춰야 한다.
- 텍스트 묘사보다 레퍼런스 이미지가 캐릭터를 훨씬 잘 고정한다. 모든 샷은 캐릭터 시트 이미지를 입력으로 넣어 만든다.
- 목소리는 영상과 따로 관리한다. 캐릭터별 음성 ID와 말투를 `bible/`에 기록한다.

## 결제 전 확인할 것

- [ ] 상업 이용(유튜브 수익화) 허용 여부와 생성물 권리 조항
- [ ] 무료 플랜의 워터마크 유무
- [ ] 한국에서의 결제·접속 가능 여부
- [ ] 월 크레딧으로 만들 수 있는 초 수 (60초 한 편에 보통 생성량의 3~5배가 든다고 가정)

## 출처

- [AgentsCamp — Best AI Video Generators in 2026](https://agentscamp.com/guides/comparisons/best-ai-video-generators-2026)
- [Pixo — 9 Best AI Video Generators](https://pixo.video/blog/best-ai-video-generators)
- [mstudio — Best AI video generators 2026](https://mstudio.ai/insights/best-ai-video-generator-2026)
- [techjournal — 19 Best AI Video Generators](https://techjournal.org/best-ai-video-generators)
- [invideo — AI animation generator (이미지 모델)](https://invideo.io/blog/ai-animation-generator/)
- [invideo — 시리즈 일관성](https://invideo.io/faq/how-do-you-create-an-ai-video-series-with-consistent/)
- [Kittl — AI video character consistency workflow](https://www.kittl.com/blogs/?p=22347)
- [benchlm — Veo 3.1 API 가격](https://benchlm.ai/md/media-pricing/veo.md)
- [developersdigest — Gemini API Veo 프리뷰 종료](https://www.developersdigest.tech/models/video-generation/google-gemini-api)
- [revid — AI 영상 가격 지수 (Sora·Veo 프리뷰 종료)](https://www.revid.ai/case-studies/ai-video-price-index)
- [DEV — Kling API 가격](https://dev.to/evan-dong/kling-ai-video-generation-pricing-complete-cost-breakdown-for-developers-2026-3fnp)
- [Kling 개발자 페이지 안내](https://kling.ai/llms.txt)
- [fal — 영상 모델 통합 API](https://fal.ai/learn/tools/ai-image-to-video-generators)
- [techsy — AI 영상 API 제공사 비교](https://techsy.io/en/blog/best-ai-video-providers)
- [ElevenLabs API 요금](https://elevenlabs.io/ko/pricing/api)
- [Higgsfield — 숏드라마 도구 비교](https://higgsfield.ai/blog/best-ai-tools-micro-dramas-2026)
- [Higgsfield Short Drama Studio 소개](https://higgsfield.ai/blog/higgsfield-short-drama-studio)
- [ImagineArt AI Drama Studio](https://www.imagine.art/ai-drama-studio)
- [Seedance 2.5 공식 소개](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)
- [CineD — Seedance 2.5 API 공개](https://www.cined.com/bytedance-seeda)
- [Kittl — Seedance 2.5 테스트](https://www.kittl.com/blogs/?p=26160)
- [타입캐스트 — 감정 표현 TTS API 비교](https://typecast.ai/kr/learn/?p=7999)
- [수퍼톤 API](https://www.supertone.ai/ko/api)
- [freeaivideohub — 제작자 17명의 공통 워크플로](https://www.freeaivideohub.com/blog/how-to-make-an-ai-drama-series)
- [SCMP — 중국 제작사들이 Seedance를 선호하는 이유](https://www.scmp.com/tech/tech-trends/article/3362333/how-bytedances-seedance-model-empowers-chinas-nascent-ai-comic-drama-industry)
- [Higgsfield — 숏드라마 도구 비교 (Dreamina Drama Studio 포함)](https://higgsfield.ai/blog/best-ai-tools-micro-dramas-2026)
- [Medium — AI 과일 드라마 제작 스택](https://medium.com/@mrhotfix/making-ai-fruit-drama-videos-in-2026-the-complete-practical-tutorial-tools-workflow-b2e68e60c4b7)
- [플래텀 — 비글루 스튜디오 베타](https://platum.kr/archives/290732)
- [aliteq — 숏드라마 제작 도구와 화당 비용](https://aliteq.com/how-to-make-an-ai-micro-drama)
- [Zemith — Dreamina 요금제와 초당 단가](https://www.zemith.com/en/learn/dreamina-pricing)
- [Dreamina — Seedance 크레딧 소모](https://dreamina.capcut.com/seedance/seedance-price)
- [aliteq — Dreamina 무료 플랜 상업 이용 제한](https://aliteq.com/how-to-use-seedance)
- [타입캐스트 — 개인 요금제](https://typecast.ai/kr/learn/ai-voice-copyright-checklist-2/)

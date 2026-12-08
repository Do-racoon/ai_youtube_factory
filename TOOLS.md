# 무엇을 쓸 것인가 (2026-12-08 기준)

AI 영상 도구는 몇 달 단위로 바뀐다. 아래는 조사 시점의 비교 글들을 종합한 것이며,
**버전·가격·상업 이용 조건은 결제 전에 각 공식 사이트에서 다시 확인한다.**

## 제작 순서와 단계별 도구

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

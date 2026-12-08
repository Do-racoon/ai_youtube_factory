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

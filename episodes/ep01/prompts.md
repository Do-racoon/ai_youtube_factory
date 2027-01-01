# 1화 무료 테스트 프롬프트

- 목적: 돈을 쓰기 전에 ① 캐릭터가 같은 얼굴로 유지되는지 ② 츤데레 표정(차가움 → 당황)이 나오는지 ③ 한국어 대사 음성이 어울리는지 확인.
- 프롬프트는 영어가 결과가 더 안정적이라 영어로 쓰고, 한국어 설명을 붙였다.
- 실존 인물·배우·작품 이름은 넣지 않는다 (GUIDELINES.md 5장).
- 결과는 아래 "기록" 칸에 남긴다: 몇 번 만에 됐는지, 무엇을 고쳤는지.

## 무료로 쓸 수 있는 곳 (2026-12 기준, 계정에서 실제 수치 확인)

| 도구 | 무료 한도 | 테스트 용도 |
| --- | --- | --- |
| Dreamina | 매일 무료 크레딧 (미국 120, 지역마다 다름) | 캐릭터 시트(Seedream), 영상(Seedance 2.0 / 2.0 Fast) |
| Kling | 매일 또는 매월 66 크레딧 (계정마다 다르다는 보고) | 같은 장면을 Kling으로 비교 |
| 타입캐스트 | 월 15,000 크레딧, 상업 이용 불가 | 세라핀·엘리안 목소리 후보 |
| ElevenLabs | 무료 플랜 | 목소리 비교 |

- 무료 결과물에는 워터마크가 붙고 상업 이용이 안 된다. 테스트 전용이며 업로드하지 않는다.
- Seedance 2.5는 1초에 37 크레딧이라 무료로는 사실상 못 쓴다. 무료 테스트는 2.0으로 하고, 2.5와의 차이는 유료 첫 달에 확인한다.

---

## 1단계. 캐릭터 시트 (이미지, Dreamina Seedream)

### 세라핀

```
Character reference sheet, photorealistic, cinematic period drama look.
An original fictional woman, 25 years old, waist-length straight silver-white hair,
pale grey eyes, tall and slender, composed and aloof posture.
Deep navy medieval-renaissance riding outfit with fine silver embroidery,
silver cloak, long dark leather gloves.
Layout: full-body front view, side view, back view,
plus three face close-ups: cold neutral, flustered with pink blush, eyes holding back tears.
Same face in every view. Soft natural window light, plain light grey background.
No text, no logo, no watermark.
```

### 엘리안

```
Character reference sheet, photorealistic, cinematic period drama look.
An original fictional man, 22 years old, messy dark brown hair, grey-green eyes,
slim build, quick playful smile.
Worn linen shirt with rolled-up sleeves, brown leather work apron,
oil smudges on his fingers.
Layout: full-body front view, side view, back view,
plus three face close-ups: teasing grin, surprised, serious and puzzled.
Same face in every view. Warm workshop light, plain light grey background.
No text, no logo, no watermark.
```

### 소품: 손난로와 도도(태엽 새)

```
Product reference sheet, photorealistic.
Two handmade objects by the same craftsman, brass, aged wood and leather:
1) a palm-sized round brass clockwork hand warmer with visible small gears and a hinged lid,
   faint warm steam rising;
2) a small brass clockwork songbird with riveted metal feathers and a wind-up key on its back.
Same materials and craftsmanship on both. Front and three-quarter views, plain dark background.
No text, no logo.
```

- 뚜껑 안쪽 'E.T.' 각인은 이미지 모델이 글자를 자주 틀린다. 나중에 편집에서 합성하는 편이 확실하다.

---

## 2단계. 핵심 장면 키프레임 (이미지)

캐릭터 시트를 레퍼런스로 넣고 만든다. 이 이미지가 영상의 첫 프레임이 된다.

### 장면 A: 눈이 마주치는 순간 (1화 S4)

```
Vertical 9:16, photorealistic period drama still.
Candlelit village ballroom at night, warm golden light, blurred dancing guests behind.
[Seraphine reference] stands still with a small brass clockwork bird perched on her shoulder.
[Elian reference] has just rushed in and stopped right in front of her, slightly out of breath.
Their eyes meet. Medium close-up two-shot, shallow depth of field, subtle film grain.
```

### 3차 대본 프롬프트 (2026-12-17, 구도 먼저)

GUIDELINES.md 3-1에 따라 첫 줄에 샷 크기·앵글·카메라를 먼저 쓴다. 모든 샷 끝에 붙일 꼬리말:
`Semi-realistic 2.5D anime-influenced style, soft painterly lighting, vertical 9:16. No text, no captions, no watermark.`

**S1-a 하늘에서 내려오는 새**
```
Extreme wide shot, high angle, aerial.
A snowy night sky between soft clouds. A small brass clockwork bird with gear-jointed wings descends through falling snow. Far below, snowy mountain slopes and a grand palace with glowing golden windows.
```
영상: `The camera follows behind the bird as it dives down through the clouds toward the palace; starts high in the clouds, ends with the palace roofs filling the frame. Smooth, no shake.`

**S1-b 창을 통과**
```
Medium shot, eye level, follow camera.
A tall arched palace window slightly open, warm golden light and waltz music spilling out into the snowy night. The small brass bird flies straight through the gap.
```
영상: `The bird flies through the open window and the camera passes through right behind it into the warm candlelit interior.`

**S1-c 연회 시작 (설정 샷)**
```
Wide shot, top-down from chandelier height, very slow descent.
A candlelit palace ballroom; the first waltz begins, couples turning in a wide circle, gowns opening like flowers. The tiny brass bird glides across the frame under the chandeliers toward an upper floor.
```

**S1-d 창가의 세라핀 (캐릭터 시트 첨부, 핵심 키프레임)**
```
Medium shot, slightly low angle, camera locked.
A small, dim, high room in the palace with a large window overlooking the glowing ballroom far below. [Seraphine reference] leans alone at the window sill, quietly looking down at the party, lonely. The small brass clockwork bird lands softly on the sill beside her hand. Faint frost on the window glass. Warm light from below on her face, cool blue moonlight behind her.
```
영상: `The bird glides in and lands on the sill beside her. She does not startle; her eyes slide toward it and a very small, soft smile appears for the first time. No blush.`

**S2 손 위의 새 (인서트)**
```
Extreme close-up, eye level, locked.
A woman's bare pale hands, with tiny white frost crystals on the fingertips, gently cupping a small warm brass clockwork bird. Soft amber glow from inside the bird's gears.
```
영상: `Where the bird touches her fingers, the frost slowly melts into tiny droplets. The bird tilts its head.`

**S2 외로움 (방의 크기)**
```
Wide shot, high angle, locked.
A large, mostly empty, dim palace room. [Seraphine reference] sits small and alone by the tall window, a tiny brass bird in her hands. Golden light and blurred dancers visible far below through the glass. Frost slowly spreading across the window panes.
```

**S4 마주침 (어깨 너머)**
```
Over-the-shoulder shot from behind Seraphine's hooded shoulder, eye level, locked.
A dim back corridor of the palace, golden light leaking from a door gap. Around the corner, [Elian reference] has just run in and stopped short, out of breath, sleeves rolled up, oil on his fingers, leather apron. He looks straight at her.
```


### 프롤로그 영상 프롬프트 (2026-12-18, Flow용)

새는 '살아 있는 새'처럼: 짧고 빠른 고개 꺾기(head jerks), 갸웃(head tilt), 콕콕 쪼기(pecking), 깃털 털기, 폴짝 뛰기. 기계라는 티는 목 톱니가 째깍 돌아가는 것으로만.

- **P1→P2 (하늘 → 외벽):** `Aerial follow shot. The small slim brass clockwork finch glides down through falling snow, flaps twice, banks sharply and flies up along the palace wall past golden windows, its little head turning left and right as it flies. Smooth continuous camera, no cuts.` (시작 P1 / 끝 P2)
- **P3 착지:** `Medium shot from outside, camera locked. The bird lands on the snowy sill with a little hop, shakes snow off its wings, then does two quick sharp head jerks left and right, like a real bird. Behind the frosted glass the woman stays still, chin on hand.`
- **P4 고개·콕콕:** `Extreme close-up, camera locked. The bird snaps its head sideways in quick jerky bird motions, tilts its head to look at the camera with one eye, then pecks the snow twice, tiny snow crystals flicking up. The small gear at its neck ticks as it turns. Lively, natural bird behavior.`
- **P5 톡톡:** `Close-up from inside, camera locked. The bird leans in and taps its beak on the frosted glass three times, tap tap tap, each tap clearing a tiny spot in the frost; it tilts its head and peeks in with one green eye. Her hand in the foreground twitches.`
- **P6 창 열기:** `Medium shot, side angle, camera locked. She looks up, hesitates for a moment, then unlatches and pushes the window open. Cold wind and snow swirl in and lift her hair. The bird hops through the gap onto the inner sill, fluffs its feathers and tilts its head up at her. Her face stays guarded and curious. No blush.`
- **P7 (기존 창가 영상)과 이어 붙인다.** P6 끝 프레임 → P7 시작 프레임이 자연스럽도록 P6을 시작 프레임, `ep01_s1d_window_bird_v1.png`를 끝 프레임으로 넣는 방법도 시험.

---

## 3단계. 영상 (Seedance 2.0 무료 / Kling 무료로 같은 장면 비교)

장면 A 키프레임을 첫 프레임으로 넣는다. 5초.

```
Their eyes stay locked. Her composed face slowly breaks:
a soft pink blush rises on her cheeks and she parts her lips but says nothing.
A thin layer of white frost slowly spreads over the brass bird's feathers on her shoulder.
He tilts his head with a small curious smile.
Very slow push-in toward her face. Candlelight flickers. No camera shake.
```

- 확인할 것: 세라핀 얼굴이 시트와 같은가 / 차가운 얼굴 → 당황한 얼굴 변화가 보이는가 / 서리가 새에만 끼는가.
- 안 되면: 같은 프롬프트로 2번 더 → 그래도 안 되면 서리와 표정 변화를 두 컷으로 나눈다.

---

## 4단계. 목소리 (타입캐스트 / ElevenLabs 무료)

같은 대사로 후보 목소리를 비교한다.

| 인물 | 대사 | 연기 지시 |
| --- | --- | --- |
| 세라핀 | 마력도 없는 남자와 춤을? 사양하지. | 차갑고 또렷하게, 끝이 살짝 떨림 |
| 세라핀 | …바보. 왜 그 말이 나와. | 혼잣말, 거의 울 것 같은 작은 목소리 |
| 엘리안 | 다행이네요. 저도 얼음 조각하고는 안 춥니다. | 여유 있게 웃으며 |
| 엘리안 | 얘가 예쁜 걸 보면 꼭 저래요. | 가볍고 다정하게, 본인은 의미를 모름 |

---

## 기록

| 날짜 | 단계 | 도구·모델 | 시도 횟수 | 결과 / 고친 점 |
| --- | --- | --- | --- | --- |
| 2026-12-15 | 캐릭터 시트 | ChatGPT 이미지 | 세라핀 약 6회, 엘리안 1회 | 실사 → 아이돌 비주얼 → 반실사 2.5D로 방향 전환 후 확정. 실존 아이돌 이름은 프롬프트에 넣지 않음 |
| 2026-12-16 | 키프레임 S4 | ChatGPT 이미지 (시트 2장 첨부) | 1회 | 두 사람 얼굴 유지 성공. 엘리안 손이 새보다 목 쪽으로 뻗은 듯 보임 |
| 2026-12-16 | 영상 S4 5초 | Kling 4.5 Preview, 480p Draft, 무료 20크레딧 | 1회 | 성공: 얼굴 유지, 새를 집는 동작, 시선 회피, 서리, 느린 줌인 모두 나옴. 아쉬움: 끝부분 볼 홍조가 과하게 진함, 새 전체가 하얗게 얼어 은색 새처럼 보임, 480p·워터마크. Draft는 14일 안에 최종본으로 변환 가능 |
| 2026-12-16 | 영상 S4 5초 (2차) | Kling 4.5 Preview, 480p Draft, 무료 20크레딧 | 1회 | 성공: 홍조를 "아주 옅게, 붉은 반점 없이", 서리를 "날개 끝에만, 새는 놋쇠색 유지"로 지시하니 둘 다 자연스럽게 나옴. 세라핀이 눈을 반쯤 내리깔고 고개를 돌리는 츤데레 연기 좋음. **S4 채택 후보** |
| 2026-12-16 | 키프레임 S0 콜드 오픈 | ChatGPT 이미지 (시트가 있는 기존 대화에서 이어서) | 3회 | 1차: 턱을 너무 치켜들고 서리가 번개처럼 보임 → 사용자 피드백: "얼굴에서 눈이 제일 중요. 그의 행동 하나하나를 보고 있다는 게 더 부끄러운 행동". 2차: 고개 수평 + 전경에 흐린 엘리안 어깨, 시선 고정 → 방향은 맞지만 전신이라 눈이 안 보임. 3차: 가슴 위 클로즈업, 또렷한 눈이 엘리안을 좇고 입은 차갑게 → **채택 후보** (`assets/keyframes/ep01_s0_cold_open_v3.png`, 1·2차도 같은 폴더에 보관). 프롬프트 요점: "her eyes give her away", "No blush", 서리는 "matte white, NOT glowing, NOT lightning" |
| 2026-12-16 | 키프레임 S3 인서트 (녹은 서리) | ChatGPT 이미지 | 1회 | 그녀가 떠난 빈자리, 서리 가장자리가 물방울로 녹고 가운데만 하얗게 남음. 위쪽에 떠나는 코트 자락과 부츠, 뒤에 엘리안. 부끄러움을 표정 대신 이 컷으로 보여 줌 → **채택 후보** (`assets/keyframes/ep01_s3_melted_frost_v1.png`) |
| 2026-12-16 | 영상 S0 5초 | Kling 4.5 Preview, 480p Draft, 무료 20크레딧 (남은 크레딧 6) | 1회 | 첫 프레임: `ep01_s0_cold_open_v3.png`. 무료 대기열이라 "1시간 이상" 대기 안내. 프롬프트: "She speaks one short cold sentence, lips moving calmly, her face composed and proud, head level. Her large clear eyes stay locked on the young man in the blurred foreground; as he shifts slightly, her eyes follow his every small movement, betraying her attention. She does not blush. Near the end, a few delicate matte-white frost crystals quietly form along the silver embroidery of her collar. Background guests stop and turn toward her. Candlelight flickers. Very slow push-in toward her eyes. Subtle natural motion, no camera shake." 결과(약 25분 대기): 얼굴·머리·의상 유지 좋음, 홍조 없음. 처음 1초는 입을 벌려 말하는데 차갑다기보다 살짝 비웃는 미소에 가까움. 이후 입을 다물고 눈이 옆(엘리안 쪽)을 향하며, 엘리안 어깨가 화면 밖으로 빠지는 동안 시선이 따라감 → "눈이 들킨다"는 연출은 절반 정도 나옴. 옷깃 서리: 브라우저 미리보기에선 놓쳤으나, 내려받은 원본을 보니 4초 무렵부터 옷깃 가장자리에 하얀 서리가 맺힘(정정). 3.5초 이후 동작은 거의 정지. Kling이 효과음/음성 트랙도 생성함(확인 필요). **5초 전체를 S0에 쓸 수 있음** |
| 2026-12-17 | 키프레임 S1-d 창가와 새 (3차 대본) | ChatGPT 이미지 (시트가 있는 기존 대화) | 1회 | 높은 아치 창, 아래로 금빛 연회장, 창턱의 새, 첫 미소, 창유리 서리. 시선이 새보다 약간 아래 → 영상에서 눈이 새로 옮겨 가게 보완. **채택** (`assets/keyframes/ep01_s1d_window_bird_v1.png`) |
| 2026-12-18 | 키프레임 S2 손 위의 새 | ChatGPT 이미지 | 1회 | 맨손으로 새를 감싼 익스트림 클로즈업, 벗어 둔 장갑, 톱니 사이 호박색 빛. **채택 후보** |
| 2026-12-18 | 키프레임 S2 외로운 방 (와이드) | ChatGPT 이미지 | 1회 | 방 구석 위에서 내려다본 넓은 방, 책장·꺼진 벽난로, 창가에 작게 앉은 세라핀, 바닥으로 번지는 서리. **채택 후보** |
| 2026-12-18 | 키프레임 S1-a 하늘의 새 | ChatGPT 이미지 | 1회 | 눈 내리는 밤하늘의 작은 새, 아래로 설산과 첨탑 궁전, 등불 단 마차 행렬. **채택 후보** |
| 2026-12-18 | 키프레임 S1-b 창 통과 | ChatGPT 이미지 | 2회 | 1차: 새가 카메라를 향해 날아 나오는 그림(방향 반대). 2차: "FROM BEHIND, flying INTO the room" 강조해 재생성 → 뒷모습은 맞으나 새 모양이 부엉이처럼 둥글어짐. 짧은 컷이라 2차 채택 후보 |
| 2026-12-18 | 키프레임 S1-c 연회장 탑뷰 | ChatGPT 이미지 | 1회 | 샹들리에 높이에서 내려다본 왈츠 원, 겨울색 드레스, 가운데 작은 새. **채택 후보** |
| 2026-12-18 | 키프레임 S3 하인 계단 | ChatGPT 이미지 | 1회 | 로우 앵글 나선 계단, 후드 쓴 세라핀이 새를 안고 내려옴, 계단마다 서리 발자국. **채택 후보** |
| 2026-12-18 | 키프레임 S4 복도 마주침 (어깨 너머) | ChatGPT 이미지 | 1회 | 전경에 흐린 후드와 은발, 정면에 놀란 엘리안(공구·빛 잃은 마력석). 얼굴 시트와 일치. **채택 후보** |
| 2026-12-18 | 키프레임 S4 새 낚아채기 | ChatGPT 이미지 | 1회 | 옆에서 본 투샷, 손 내민 엘리안, 새를 가슴에 끌어안고 어깨를 돌린 세라핀, 시선은 그에게. **채택 후보** |
| 2026-12-18 | 키프레임 S4 엘리안 "손이 많이 차시네요" | ChatGPT 이미지 | 1회 | 목 뒤를 긁으며 부드럽게 웃는 엘리안, 화면 아래 새를 쥔 그녀의 손. **채택 후보** |
| 2026-12-18 | 키프레임 S4 바닥 서리 | ChatGPT 이미지 | 1회 | 바닥 높이, 그녀 부츠에서 나뭇가지처럼 뻗는 흰 서리, 맞은편에 엘리안의 작업 부츠. 번개처럼 보이지 않음. **채택 후보** |
| 2026-12-18 | 키프레임 S5 "…내일?" | ChatGPT 이미지 | 1회 | 위에서 본 클로즈업, 후드가 흘러내린 채 새를 내려다보는 놀라고 설레는 얼굴, 발밑 서리 반쯤 녹음. **채택 후보** |
| 2026-12-18 | 영상 S1-d 창가와 새 | **Google Flow, Gemini Omni 1.2 Flash, 프레임(시작 프레임) 모드, 9:16, 720p, 5초, 무료 15크레딧** | 1회 | 약 1분 만에 완성. 얼굴·머리·의상이 키프레임과 거의 같음, 720p라 Kling 480p 초안보다 선명. 시선이 새로 옮겨 가고 미소, 새가 날개를 퍼덕임, 창밖 눈과 연회장도 움직임. 미소가 "아주 작은"보다는 큼. 오른쪽 아래 작은 별 모양 표시(무료 표식 추정). **채택 후보** |
| 2026-12-18 | 영상 S4 새 낚아채기 (2인) | Google Flow, Omni 1.2 Flash, 같은 설정, 무료 15크레딧 | 1회 | 두 사람 얼굴·의상 5초 내내 유지. 엘리안 손짓→웃음, 세라핀은 새를 내려다봤다가 다시 그를 봄. 다만 "새가 건너가려다 낚아채는" 빠른 동작은 거의 안 나옴(이미 품에 안은 상태 유지). 동작은 컷을 나눠(새 폴짝 → 낚아챔) 다시 시도할 것. **부분 성공** |
| 2026-12-18 | 영상 S1 오프닝 비행 (하늘→창) | Google Flow, Omni 1.2 Flash, **시작 프레임 = 하늘(S1-a), 끝 프레임 = 창 통과(S1-b v2)**, 9:16, 720p, 5초, 무료 15크레딧 | 1회 | 한 번의 연속 카메라 이동으로 구름 → 설산 위 궁전 → 정문 위를 지나 → 빛나는 아치 창 앞까지 내려옴. 컷 없이 자연스러움. 단점: 끝 프레임의 새가 부엉이처럼 둥근 모양이라 중반부터 새 모양이 바뀜(앞 컷의 날씬한 새와 다름). 끝 프레임용 창 통과 이미지를 날씬한 새로 다시 만들면 해결. **채택 후보** |
| 2026-12-18 | 키프레임 프롤로그 P2 외벽 비행 | ChatGPT 이미지 | 1회 | 금빛 창들이 늘어선 궁전 외벽을 따라 오르는 날씬한 새, 꼭대기 탑에 어두운 창. **채택 후보** |
| 2026-12-18 | 키프레임 P3 창턱 착지 (창 밖에서) | ChatGPT 이미지 | 1회 | 눈 쌓인 바깥 창턱에 앉은 새, 서리 낀 유리 너머 턱 괸 세라핀. **채택 후보** |
| 2026-12-18 | 키프레임 P4 고개 돌리기·콕콕 | ChatGPT 이미지 | 1회 | 새 익스트림 클로즈업, 고개를 옆으로 꺾고 눈을 쪼는 순간, 초록 눈·태엽 열쇠·목 톱니. **채택 후보** |
| 2026-12-18 | 키프레임 P5 유리 톡톡 (세라핀 시점) | ChatGPT 이미지 | 1회 | 고사리 모양 서리 낀 유리 너머 부리로 두드리는 새, 전경에 그녀의 손. **채택 후보** |
| 2026-12-18 | 키프레임 P6 창을 열어 줌 | ChatGPT 이미지 | 1회 | 걸쇠를 풀고 창을 미는 세라핀, 눈발과 바람에 날리는 머리카락, 안으로 뛰어드는 새. 경계하면서도 궁금한 얼굴. **채택 후보** |
| 2026-12-18 | 키프레임 S3~S5 새 문 앞 장면 14컷 (1인칭/3인칭 교차) | ChatGPT 이미지 | 1~4회 | 검수(GUIDELINES 3-2) 후 재생성: n1 노크(1·2차 그녀가 창을 봄 → 3차 뒷모습으로 문을 보게 해 통과), n2 매무새(볼 홍조 → 2차 통과), n3 튀어나옴(1차 떠 있는 손 → 2차 손 정상 → 사용자 지적 "도망가는 새는 정면이어야" → 3차 정면이나 부엉이 얼굴 → 4차 눈이 옆에 붙은 날씬한 새로 통과), n5 엘리안 시점(손이 그녀 가슴 쪽 → 2차 손을 들어 올린 채 떨어뜨려 통과), n6 낚아챔(시선이 딴 데 → 2차 그를 봄), n9 내밂(새가 그를 봄 → 2차 그녀에게 기댐), n10 멀어짐(다가오는 걸로 보임 → 2차 뒷모습), n12 도도 시점(홍조·활짝 웃음 → 2차 부드러운 미소). 나머지(n2b, n7, n8, n8b, n11, n13)는 1차 통과. **전부 채택** |
| 2026-12-18 | 키프레임 n2c 문틈으로 내다보는 얼굴 (복도 쪽 클로즈업) | ChatGPT 이미지 | 1회 | 사용자 연출 "살며시 문을 열 때 그녀 얼굴 → 뽀로롱 하고 새가 툭 → 놀라 뒤따라 나옴"의 시작 화면. 끝 화면은 n3 v4(정면으로 날아오는 새). 문이 화면 왼쪽으로 두 컷이 이어짐. 검수 통과. **채택** |
| 2026-12-18 | 키프레임 k1~k3 "도도와 함께 날아가는 카메라" (사용자 연출 확정본) | ChatGPT 이미지 | 각 1회 | k1 방 안 그녀 뒤 허리 높이, 문틈 빛 / k2 도도 시점으로 뒤돌아봄: 뛰쳐나오는 그녀, 오른쪽 엘리안, 화면 아래 날개 끝 / k3 엘리안 손가락으로 날아드는 도도, 웃는 엘리안, 뒤에 멈칫한 그녀. 문 방향(안에서 오른쪽 틈 = 밖에서 왼쪽 문)까지 이어짐 확인. 모두 검수 통과. n2c·n3 v4(정면 새)는 이 연출로 대체되어 예비용 |
- 2026-12-18 이후 생성분은 사용자 지시로 즉시 내려받지 않고 브라우저 메모리에 보관, 나중에 한 번에 로컬 저장.

### S4 영상 프롬프트 (2차, 채택)

```
Their eyes stay locked for a moment. He gently picks up the small brass clockwork bird from her shoulder with his fingertips and smiles. She stays still, trying to keep a cold proud face, then glances away. Her skin tone stays natural: only a very faint, barely visible rosy tint on her cheeks, no red patches. A delicate thin line of white frost forms only on the tips of the bird's wing feathers; the bird stays mostly brass gold. Candlelight flickers, guests keep dancing softly in the background. Very slow push-in toward her face. Subtle natural motion, no camera shake.
```

- 교훈: 감정 표현(홍조·서리)은 "아주 옅게", "끝에만", "원래 색 유지"처럼 범위를 좁혀야 과하지 않다.

# 1화 이음 프롬프트 (컷마다 다음 컷으로 넘어가는 방법)

컷 하나 = 영상 하나. 프롬프트의 `FIRST SECOND`는 앞 컷을 받는 부분, `LAST SECOND`는 다음 컷으로 넘기는 부분이다.

- **이어 찍기:** 다음 컷의 그림을 끝 프레임으로 넣는다. 이 영상의 마지막 화면이 다음 영상의 첫 화면이라 끊김이 없다.
- **시선으로 잇기:** 인물이 무언가를 보는 순간 끊고, 다음 컷은 그 대상(또는 그 눈으로 본 화면)으로 시작한다.
- **동작으로 잇기:** 손이나 몸이 움직이는 도중에 끊고, 다음 컷이 같은 동작의 이어지는 부분으로 시작한다.
- **소리로 잇기:** 다음 컷의 소리를 이 컷 끝 0.5초에 먼저 깐다.

모든 프롬프트 끝에 붙이는 문장: `Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.`

네거티브 프롬프트(지원하는 사이트만): `owl face, front-facing bird eyes, extra wings, extra fingers, fused fingers, masculine hands on the woman, face change, hairstyle change, text, watermark, flicker, sudden cut`

> **2026-12-28 변경:** 도입부는 A1~A11로 새로 짰다. P1~P10은 쓰지 않는다. A1~A11 프롬프트는 `video_queue.md` 01~11번, 이음 방법은 `storyboard.md`를 본다.

## P1 하늘에서 내려오는 새 → P2

- 방법: **이어 찍기** · 5초 · 3인칭 → 1인칭 도도
- 시작 프레임: `ep01_s1a_sky_bird_v1.png` / 끝 프레임: `ep01_p2b_pov_dodo_dive_v1_upscaled.png`
- 이음: 새의 등을 넘어 새의 눈이 된다. 끊김 없음
- 대사·소리: 바람 + 먼 왈츠

```
One continuous move, third person into first person. Extreme wide aerial shot: the small slim brass clockwork finch glides toward the glowing palace, one eye fixed on a single lone window high in the tallest tower. The camera chases it from a three-quarter rear angle, accelerates, rises over its back between the beating brass wings and becomes the bird's own eyes. LAST SECOND: we are inside the bird's view, diving along the snowy palace wall, brass wing tips flickering at the frame edges. No cuts. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P2 외벽을 타고 급강하 → P3

- 방법: **이어 찍기** · 5초 · 1인칭 도도 → 3인칭
- 시작 프레임: `ep01_p2b_pov_dodo_dive_v1_upscaled.png` / 끝 프레임: `ep01_p3_sill_landing_v3.png`
- 이음: 새의 눈에서 빠져나와 도도의 어깨 너머로 착지
- 대사·소리: 날갯짓, 눈 밟는 소리

```
One continuous move, first person back into third person. FIRST SECOND: same dive along the snowy wall. The one candle-lit arched window rushes closer and fills the frame. Just before the sill the camera slips out of the bird's eyes, swings behind it and settles low over its shoulder as it flares its wings and lands, snow puffing up. LAST SECOND: over the bird's shoulder, it looks up through the frosted glass at a lonely silver-haired young woman, chin on her hand, eyes lowered to the banquet lights far below. She does not notice the bird. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P3 창턱 착지, 유리 너머의 그녀 → P4

- 방법: **이어 찍기** · 5초 · 3인칭 · 도도 어깨 너머
- 시작 프레임: `ep01_p3_sill_landing_v3.png` / 끝 프레임: `ep01_p3a_tea_warm_v1.png`
- 이음: 유리 안쪽으로 천천히 다가가며 찻잔에서 멈춘다
- 대사·소리: 왈츠가 멀어지고 찻물 김 소리

```
Outside the frosted window, over the bird's shoulder, slow dolly-in through the clear patch in the frost while the bird slides out of focus into the lower left corner. She sighs, turns away from the banquet lights and sits back at a small round table where a cup of tea is steaming; an empty chair stands opposite. LAST SECOND: her slender fingertips hover one centimetre from the warm cup, a small careful hope on her face. The bird watches, motionless. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P4 찻잔에 손을 대려는 순간 → P4+

- 방법: **이어 찍기** · 5초 · 3인칭 · 창밖에서 · 고정
- 시작 프레임: `ep01_p3a_tea_warm_v1.png` / 끝 프레임: `ep01_p3b_tea_freezes_v2.png`
- 이음: 손끝이 닿은 자리에서 얼음이 번져 나간다
- 대사·소리: 쩌적—

```
Camera locked outside the window. FIRST SECOND: normal warm tea, soft steam. Her fingertips touch the side of the cup. The ice is born exactly at her fingertips and races outward from them: fan-shaped frost ferns spread from each finger over the porcelain, then across the tea, then down onto the saucer. Nothing freezes before her hand touches it. The steam dies. LAST SECOND: the tea is a disc of ice, her fingertips still on the cup, weary resignation in her eyes: again. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P4+ 손끝에서 번지는 얼음 (끼워 넣는 확대 컷) → P5

- 방법: **동작으로 잇기** · 5초 · 익스트림 클로즈업 · 고정
- 시작 프레임: `ep01_p3x_ice_from_fingertips_v1.png` / 끝 프레임: 없음
- 이음: P4a 한가운데에 1~2초 끼워 넣는다. 손가락이 떨어지는 동작에서 P4a의 끝으로 돌아간다
- 대사·소리: 쩌저적, 유리 같은 소리

```
Extreme macro, camera locked, shallow focus. Slender female fingertips rest on a warm porcelain cup. From the exact contact points white frost ferns grow outward, branch by branch, crackling, toward the clean warm side of the cup; a skin of ice slides across the tea surface away from her fingers and the last steam goes out. Growth always moves away from the hand. LAST SECOND: the frost reaches the far rim and stops; the fingertips slowly lift off, leaving five clear prints in the ice. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P5 고개 갸웃, 콕콕 → P6

- 방법: **시선으로 잇기** · 5초 · 3인칭 · 익스트림 클로즈업
- 시작 프레임: `ep01_p4_peck_headturn_v1.png` / 끝 프레임: 없음
- 이음: 부리를 뒤로 뺀 순간 끊고, 다음 컷 첫 소리가 '톡'
- 대사·소리: 째깍, 콕

```
Extreme close-up of the brass finch on the snowy sill, shallow focus. FIRST SECOND: its eye is fixed on the frozen teacup behind the glass (off-screen right). It jerks its head left, right, tilts it, thinking; pecks the snow once as if deciding. LAST SECOND: it turns its body toward the glass, raises its head and draws its beak back, ready to knock. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P6 톡톡톡, 놀라 돌아봄 → P7

- 방법: **이어 찍기** · 5초 · 3인칭 · 창밖에서 · 고정
- 시작 프레임: `ep01_p3b_tea_freezes_v2.png` / 끝 프레임: `ep01_p5c_startled_knock_v1.png`
- 이음: 눈이 마주친 채로 멈춘다
- 대사·소리: 톡, 톡, 톡 → 정적

```
Camera locked outside the window. FIRST SECOND: she still looks at the frozen cup. The bird hops up into the lower left foreground and knocks on the glass with its beak: tap, tap, tap. On the third tap she whips her head round, half rises, one hand flies to her chest. LAST SECOND: her wide eyes find the bird and lock on it. Nobody ever comes to this tower. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P7 창가로 다가와 창을 연다 → P8

- 방법: **이어 찍기** · 5초 · 3인칭 · 창밖에서
- 시작 프레임: `ep01_p5c_startled_knock_v1.png` / 끝 프레임: `ep01_p6_open_window_v5.png`
- 이음: 사람을 찾던 눈이 아래로 내려온다
- 대사·소리: 걸쇠, 바람

```
FIRST SECOND: hand on her chest, eyes on the sound. She rises, comes toward the camera to the window, unlatches it and pushes the pane open with one hand; wind and snow rush in and lift her hair. Her eyes search the empty night at eye level for a person and find nobody. LAST SECOND: her gaze drops to the small bird on the sill, surprise melting into curiosity; the bird looks up at her. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P8 손을 뻗다 멈춤 → P9

- 방법: **이어 찍기** · 5초 · 3인칭 · 느린 다가가기
- 시작 프레임: `ep01_p6_open_window_v5.png` / 끝 프레임: `ep01_p6b_reach_and_stop_v1.png`
- 이음: 닿기 직전에 멈춘 손
- 대사·소리: 바람이 잦아든다

```
Same camera, very slow push-in. FIRST SECOND: she looks down at the bird. Without thinking she reaches one slender hand toward it. A few centimetres away cold mist pours off her fingertips and a snowflake turns to ice in the air. LAST SECOND: she stops dead and grips her own wrist with the other hand to hold it back, fear and longing in her eyes, whispering a warning. Eyes never leave the bird. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P9 도도가 스스로 올라탐 → P10

- 방법: **이어 찍기** · 5초 · 3인칭 · 같은 자리
- 시작 프레임: `ep01_p6b_reach_and_stop_v1.png` / 끝 프레임: `ep01_p6c_dodo_hops_on_v1.png`
- 이음: 한기가 흩어지고 숨이 멎는다
- 대사·소리: 폴짝, 태엽 틱

```
Same camera. FIRST SECOND: the held-back hand trembles. The bird tilts its head left, right, then hops by itself onto the back of her hand, wings half open for balance. Amber light glows between its gears and the cold mist blows apart and vanishes. It does not freeze. LAST SECOND: she holds her breath, eyes wide on the bird, amber light reflected in them. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P10 뺨에 닿은 온기, 첫 미소 → P11

- 방법: **이어 찍기** · 5초 · 3인칭 · 클로즈업으로
- 시작 프레임: `ep01_p6c_dodo_hops_on_v1.png` / 끝 프레임: `ep01_p7c_first_smile_v1.png`
- 이음: 새를 뺨까지 들어 올린다
- 대사·소리: 오르골 왈츠가 가까워진다

```
Slow push-in to a close-up. FIRST SECOND: she still does not breathe. Very carefully she brings her other hand under the bird and lifts it to her cheek; it leans in and touches its beak to her cheekbone. LAST SECOND: her eyes grow moist, she breathes out one word and a small trembling real smile appears, the first in a long time. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## P11 첫 미소에서 손으로 → 2-1

- 방법: **이어 찍기** · 5초 · 3인칭 · 손으로 내려감
- 시작 프레임: `ep01_p7c_first_smile_v1.png` / 끝 프레임: `ep01_s2_hands_bird_v5.png`
- 이음: 손을 따라 카메라가 내려간다
- 대사·소리: 그녀의 노래가 시작된다

```
FIRST SECOND: hold on her smile. She lowers the bird from her cheek; the camera follows her hands down and pushes in to an extreme close-up from the side. LAST SECOND: slender fingers begin to stroke the feathers on its back, the last thread of mist fading, amber light glowing through her fingers. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## 2-1 도도를 쓰다듬는 손 → 2-2

- 방법: **동작으로 잇기** · 5초 · 3인칭 · 익스트림 클로즈업
- 시작 프레임: `ep01_s2_hands_bird_v5.png` / 끝 프레임: 없음
- 이음: 주머니로 내려가는 손에서 끊고, 손난로를 든 손으로 받는다
- 대사·소리: 노래 계속

```
Extreme close-up from the side, camera locked. Slender female fingers stroke the feathers once, twice; the bird fluffs up and leans in. LAST SECOND: her stroking hand stops as if she remembers this warmth, then slips out of frame downward toward her pocket. Five fingers on each hand. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## 2-2 손난로와 같은 각인 → 2-3

- 방법: **소리로 잇기** · 5초 · 익스트림 클로즈업 · 초점 이동
- 시작 프레임: `ep01_s2_et_insert_v3.png` / 끝 프레임: 없음
- 이음: 노크 소리에 손과 새가 동시에 움찔한다
- 대사·소리: (시녀) 똑똑

```
Extreme close-up. FIRST SECOND: her hand brings the old brass hand warmer up into frame beside the bird, lid open. Slow rack focus from the mark in the lid to the same mark on the inner wing as a slim fingertip lifts it. LAST SECOND: both marks glint together; then a knock from off-screen makes her fingers flinch and the bird snaps its head toward the door. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## 2-3 넓은 방, 이번엔 도도와 함께 → 3-1

- 방법: **소리로 잇기** · 5초 · 3인칭 · 와이드 · 하이
- 시작 프레임: `ep01_s2_lonely_wide_v1.png` / 끝 프레임: 없음
- 이음: 낯선 노크 소리가 다음 컷까지 이어진다
- 대사·소리: 멀어지는 발소리 → 똑똑

```
Wide high-angle shot, extremely slow pull-out. FIRST SECOND: she sits small by the tall window, head turned toward the door, the maid's voice still echoing. The footsteps outside fade. She lowers her head to the bird glowing in her lap. LAST SECOND: stillness, then a new, unfamiliar knock on the door; she looks up. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## 3-1 노크 → 3-2

- 방법: **동작으로 잇기** · 5초 · 3인칭 · 와이드 · 그녀 뒤
- 시작 프레임: `ep01_n1_knock_v4.png` / 끝 프레임: 없음
- 이음: 손이 머리로 올라가는 동작을 다음 컷이 이어받는다
- 대사·소리: 실례합니다?

```
Wide shot from behind her, camera locked. She stands frozen, back to us, staring at the heavy door on the right. The bird on her shoulder snaps its head to the door. LAST SECOND: she starts to turn her head over her left shoulder, one hand rising toward her hair. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 3-2 매무새 정돈 → 3-3

- 방법: **시선으로 잇기** · 5초 · 3인칭 · 미디엄 클로즈업
- 시작 프레임: `ep01_n2_tidy_v7.png` / 끝 프레임: 없음
- 이음: 문고리를 보는 눈 → 문 반대편, 그의 눈
- 대사·소리: 혹시 여기 새 한 마리 안 왔나요?

```
Medium close-up, camera locked. FIRST SECOND: her hand arrives at her hair and tucks it behind her ear. Eyes darting to the door on the right, she pulls her collar straight and presses her lips together. The bird stays on the same shoulder, puzzled. Her mouth stays closed. LAST SECOND: she fixes her eyes on the door handle, breathes in and steps toward the right edge of the frame. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 3-3 문틈의 눈, 그리고 첫 눈맞춤 → 4-1

- 방법: **시선으로 잇기** · 5초 · 1인칭 · 엘리안 · 문 바로 앞
- 시작 프레임: `ep01_n2e_pov_him_eye_gap_v2.png` / 끝 프레임: `ep01_n2f_pov_him_she_appears_v2.png`
- 이음: 서로를 보고 멈춘 두 사람을 옆에서 받는다
- 대사·소리: 날갯짓 소리 → 문을 미는 소리 → 소리가 멀어진다

```
First-person view through the young man's eyes, standing right in front of the door in the corridor, slight breathing sway. FIRST SECOND: the walnut door is ajar a hand's width; in the gap one of her eyes, open and shy, looks up at us; she blinks once, softly. SECOND TWO: brass feathers rustle, the bird springs from her shoulder through the gap and past the lens to the upper right; our view flinches back one step so the whole gold-framed doorway comes into view. LAST TWO SECONDS, slowing down: she pushes the door OUTWARD toward us with one flat hand, the leaf swinging to the left edge, and steps to the sill, hair and coat lifted; her eyes come straight into the lens and meet ours, surprised. Nobody moves for a heartbeat. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Every person is an adult. Only one bird, small slim brass clockwork finch, sparrow-sized; its head, neck and body always line up with its flight direction. Semi-realistic 2.5D anime-influenced style. No text, no camera shake, no cross-dissolve. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes. The door leaf is hinged on the side nearest the camera and swings outward into the corridor.
```

## 4-1 문턱에 걸린 그녀를, 그가 받는다 → 4-2

- 방법: **이어 찍기** · 5초 · 3인칭 · 옆에서 · 허리 높이, 거의 고정
- 시작 프레임: `ep01_t0_trip_at_sill_v1.png` / 끝 프레임: `ep01_t1b_caught_at_sill_v1.png`
- 이음: 받아 안은 순간이 다음 컷의 첫 화면이 된다
- 대사·소리: 「…아,」 → 구두가 턱에 걸리는 소리, 탁 → 등불이 바닥에 놓이는 소리

```
Side view in the corridor, camera at waist height, nearly locked, the doorway on the LEFT, the young man on the RIGHT one step in front of her. FIRST SECOND, slightly slowed: he stares at her dazed, lantern hanging in his hand; she looks past him for the bird and steps forward; the toe of her back boot catches on the raised stone sill. THEN at full speed: she pitches forward; he wakes, drops the lantern to the floor, takes one step in and catches her against him, one arm around her back over the velvet coat, the other hand on her sleeve, knees bending to take her weight. LAST SECOND: both stop, faces close, breathing. Her bare hands hover and never touch him. Her face stays exactly the same person in every frame: mature oval face of a 25-year-old woman, slim V-line jaw, small nose, short philtrum, calm soft eyes, tiny beauty mark under her right eye; tall adult body about 7.5 to 8 heads tall, head narrower than the shoulders, long neck, arms and legs, proportions never shrinking or turning childlike; no warping, no melting, no change of age, features never smear while the head moves; keep head movement small and slow. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Every person is an adult. Only one bird, small slim brass clockwork finch, sparrow-sized; its head, neck and body always line up with its flight direction. Semi-realistic 2.5D anime-influenced style. No text, no camera shake, no cross-dissolve. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes. The door leaf is hinged on the side nearest the camera and swings outward into the corridor.
```

## 4-2 반 바퀴 돌아, 시간이 멈춘다 → 4-3

- 방법: **이어 찍기** · 5초 · 3인칭 · 반 바퀴 돌며 다가가 멈춤
- 시작 프레임: `ep01_t1b_caught_at_sill_v1.png` / 끝 프레임: `ep01_t2_catch_v5.png`
- 이음: 시간이 멈추고, 그녀의 눈으로 들어간다
- 대사·소리: 옷자락 소리 → 모든 소리가 끊긴다 → 심장 소리 한 번

```
Start exactly from the catch. The momentum of her fall carries them on: holding her over the coat, he turns with her in one smooth half circle, the camera gliding the opposite way and closer, so she ends on the right with the windows behind her and he on the left with the doorway behind him. As they turn everything falls into extreme slow motion and all sound fades. LAST TWO SECONDS: they stand still, she leans back in his arm, face turned up, he bends over her, eyes locked. Tiny snow-light motes drift in the lantern glow. Her bare hands hover, faint cold mist at the fingertips. Nobody speaks. Her face stays exactly the same person in every frame: mature oval face of a 25-year-old woman, slim V-line jaw, small nose, short philtrum, calm soft eyes, tiny beauty mark under her right eye; tall adult body about 7.5 to 8 heads tall, head narrower than the shoulders, long neck, arms and legs, proportions never shrinking or turning childlike; no warping, no melting, no change of age, features never smear while the head moves; keep head movement small and slow. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Every person is an adult. Only one bird, small slim brass clockwork finch, sparrow-sized; its head, neck and body always line up with its flight direction. Semi-realistic 2.5D anime-influenced style. No text, no camera shake, no cross-dissolve. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-3 그녀의 눈에 비친 그 → 4-4

- 방법: **시선으로 잇기** · 5초 · 1인칭 · 세라핀 · 품에 기대 올려다봄
- 시작 프레임: `ep01_t3_pov_her_elian_v2.png` / 끝 프레임: 없음
- 이음: 서로의 눈으로 자리를 바꾼다
- 대사·소리: 심장 소리, 등불 타는 소리

```
First-person view through her eyes, looking up from his arm, extreme slow motion, tiny breathing sway. The young man leans over us and looks straight into the lens, large grey eyes with lantern light in them, startled and worried; he blinks once and forgets to breathe, his hanging hair sways slightly. The lantern glows behind his head. Her face stays exactly the same person in every frame: mature oval face of a 25-year-old woman, slim V-line jaw, small nose, short philtrum, calm soft eyes, tiny beauty mark under her right eye; tall adult body about 7.5 to 8 heads tall, head narrower than the shoulders, long neck, arms and legs, proportions never shrinking or turning childlike; no warping, no melting, no change of age, features never smear while the head moves; keep head movement small and slow. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Every person is an adult. Only one bird, small slim brass clockwork finch, sparrow-sized; its head, neck and body always line up with its flight direction. Semi-realistic 2.5D anime-influenced style. No text, no camera shake, no cross-dissolve. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-4 그의 눈에 비친 그녀 → 4-5

- 방법: **시선으로 잇기** · 5초 · 1인칭 · 엘리안 · 내려다봄, 아주 느린 푸시인
- 시작 프레임: `ep01_t4_pov_him_seraphine_v4.png` / 끝 프레임: 없음
- 이음: 그녀가 정신을 차리고 몸을 세우며 새를 찾는다
- 대사·소리: (엘리안 V.O.) …와. → 삐로로~!

```
First-person view through his eyes, looking down at her from above as she leans back in his arm, extreme slow motion, very slow push-in. Her chin is lifted and she looks straight UP at us, eyes, cool composure gone for one second; she blinks once, slowly. Hair drifts, mist curls from her small hand which touches nothing. LAST SECOND: a bird sings above; time snaps back, only her eyes flick up toward the sound and her lips close, composure returning. Her face stays exactly the same person in every frame: mature oval face of a 25-year-old woman, slim V-line jaw, small nose, short philtrum, calm soft eyes, tiny beauty mark under her right eye; tall adult body about 7.5 to 8 heads tall, head narrower than the shoulders, long neck, arms and legs, proportions never shrinking or turning childlike; no warping, no melting, no change of age, features never smear while the head moves; keep head movement small and slow. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Every person is an adult. Only one bird, small slim brass clockwork finch, sparrow-sized; its head, neck and body always line up with its flight direction. Semi-realistic 2.5D anime-influenced style. No text, no camera shake, no cross-dissolve. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-5 그의 손에 닿기 직전, 낚아챈다 → 4-6

- 방법: **이어 찍기** · 5초 · 3인칭 · 엘리안 어깨 너머 · 거의 고정
- 시작 프레임: `ep01_r7_midair_snatch_v4.png` / 끝 프레임: `ep01_r8_hold_proof_v6.png`
- 이음: 새를 품에 안고 눈을 들어 그를 본다
- 대사·소리: 탁! → 숨소리

```
Over his left-foreground shoulder, camera nearly locked. FIRST SECOND: the bird is still free, gliding down toward his open palm; her two slim adult hands are already coming in from above and below it, not touching yet. SECOND TWO: just before it lands, her hands close softly around it in mid-air like catching a falling leaf, gentle and quick, never squeezing; the wings fold inside her palms. She straightens up and draws it to her chest, the swing of her hair and coat settling. His empty palm stays hanging in the air. LAST SECOND: she lifts her chin and glares coldly straight into his eyes at the upper left. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Every person is an adult. Only one bird, small slim brass clockwork finch, sparrow-sized; its head, neck and body always line up with its flight direction. Semi-realistic 2.5D anime-influenced style. No text, no camera shake, no cross-dissolve. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-6 머리 긁적이며 싱긋 → 4-7

- 방법: **시선으로 잇기** · 5초 · 3인칭 · 세라핀 어깨 너머
- 시작 프레임: `ep01_n4_elian_scratch_grin_v3.png` / 끝 프레임: 없음
- 이음: 그의 눈이 새로 내려가면 새를 안은 그녀로
- 대사·소리: 혹시… 그 새, 돌려받을 수 있을까요?

```
Medium close-up over her shoulder, camera locked. FIRST SECOND: he blinks at her. He scratches the back of his head with a big rough hand, grins apologetically and asks a short question, eyes on hers. LAST SECOND: his eyes drop to the bird in her arms and he opens his palm toward it. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-7 증거 있어요? → 4-8

- 방법: **시선으로 잇기** · 5초 · 3인칭 · 엘리안 어깨 너머
- 시작 프레임: `ep01_r8_hold_proof_v6.png` / 끝 프레임: 없음
- 이음: 아래로 내려간 눈을 따라 그녀의 시점으로
- 대사·소리: 이 새가 당신 거라는 증거가 있어요?

```
Over his shoulder, very slow push-in. She hugs the bird tighter and glares straight into his eyes at the upper left, cold and guarding, chin slightly up, and speaks one short proud sentence without looking away. The bird looks up at her face. LAST SECOND: she feels something warm against her fingers and only then her eyes slide down to the bird. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-8 품 속 도도, 사라지는 한기 → 4-9

- 방법: **시선으로 잇기** · 5초 · 1인칭 · 세라핀
- 시작 프레임: `ep01_n7_pov_her_dodo_peek_v5.png` / 끝 프레임: 없음
- 이음: 시선이 앞치마를 타고 그의 얼굴로 올라간다
- 대사·소리: 제 동생 같은 거거든요. …도도야.

```
First-person view looking down at her own left hand, palm up, wrist straight, the bird sitting on it with folded wings; only this one hand is in the picture and it hardly moves. The mist around her fingertips thins where the warm brass touches them. A man's voice says a name; the bird's head pops up at the sound. LAST SECOND: the bird turns toward the voice and our view tilts up along his boots and apron. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-9 첫인사 → 4-10

- 방법: **시선으로 잇기** · 5초 · 3인칭 · 미디엄
- 시작 프레임: `ep01_n8b_elian_greet_v5.png` / 끝 프레임: 없음
- 이음: 그가 가리킨 날개로
- 대사·소리: 날개깃에 이름이 있어요. 엘리안 트루프!

```
Medium shot over her shoulder, camera locked. FIRST SECOND: he remembers his manners, stands up straight, shoulders relaxed, and raises one hand in a simple small wave with a warm bright smile, eyes on her. He says his name in an easy friendly voice. A tiny pause: she does not answer; his smile turns a little crooked, he tilts his head. LAST SECOND: his raised hand lowers and points a finger at the bird's wing. Calm and likeable, never nervous, no fidgeting. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-10 날개깃의 이름 → 4-11

- 방법: **동작으로 잇기** · 5초 · 1인칭 · 세라핀
- 시작 프레임: `ep01_n8_pov_wing_name_v3.png` / 끝 프레임: 없음
- 이음: 내려가는 손이 다음 컷의 내미는 손이 된다
- 대사·소리: (V.O.) …그의 이름이었다

```
First-person extreme close-up. Her slender fingertip spreads one brass wing open; candle-coloured light slides along the feathers and stops on the engraving. The bird holds still. LAST SECOND: her fingers slowly let the wing fold shut, and her hands sink. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-11 내밀었다가 도로 품으로 → 4-12

- 방법: **이어 찍기** · 5초 · 3인칭 · 투샷 → 클로즈업
- 시작 프레임: `ep01_n9_offer_v5.png` / 끝 프레임: `ep01_q1_tear_v5.png`
- 이음: 내민 손이 도로 가슴으로, 카메라는 얼굴로
- 대사·소리: 음악이 한 음으로 줄어든다

```
FIRST SECOND: two-shot, she holds the bird out on her palm without looking at him. The bird keeps its back to him and looks only at her. Her arm trembles; the camera pushes in past his shoulder as she pulls the bird back to her chest with both hands. LAST SECOND: close-up, she looks down at the bird, lips pressed tight, a tear welling on her lower lid but not falling. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-12 맺히는 눈물에서 그의 눈으로 → 4-13

- 방법: **시선으로 잇기** · 5초 · 3인칭 · 클로즈업
- 시작 프레임: `ep01_q1_tear_v5.png` / 끝 프레임: 없음
- 이음: 젖은 눈과 마주친 그의 얼굴로
- 대사·소리: (V.O.) 얘만, 얼지 않았는데

```
Close-up, almost still. She blinks once; the tear trembles and catches the lantern light. The bird nudges her finger. LAST SECOND: she notices his shadow move and lifts her wet eyes toward him. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-13 당황해서 맡김 → 4-14

- 방법: **동작으로 잇기** · 5초 · 3인칭 · 세라핀 어깨 너머
- 시작 프레임: `ep01_q2_elian_panics_v3.png` / 끝 프레임: 없음
- 이음: 앞으로 뻗은 두 손이 확대 컷으로 이어진다
- 대사·소리: 빌려 드릴게요! 맡아 주세요, 네?

```
Medium close-up over her shoulder, camera locked. FIRST SECOND: he meets her wet eyes and freezes, breath caught, eyebrows drawing up. His lips open and close once before the words come; he shakes his head a little, a small natural fluster, never exaggerated. LAST TWO SECONDS: he leans in slightly and holds out both open hands, palms up, slowly and gently toward the bird in her hands. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-14 손이 닿고, 소스라쳐 뗀다 → 4-15

- 방법: **이어 찍기** · 5초 · 익스트림 클로즈업 → 투샷
- 시작 프레임: `ep01_q3_hands_touch_v3.png` / 끝 프레임: `ep01_q4_she_fears_v6.png`
- 이음: 정지한 순간 → 확 물러나는 카메라
- 대사·소리: 소리가 멎었다가 숨소리로 돌아온다

```
FIRST SECOND: extreme close-up, his large rough hands close gently around her small white hands and push the bird softly toward her. Everything slows down. Pale mist curls up around his knuckles. Her fingers twitch. Then she jerks away and the camera pulls back fast. LAST SECOND: two-shot, she clutches the bird to her chest, mist bursting from her fingers, staring in horror at his still-open hand; he looks at her face, calm and puzzled. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-15 얼려 버렸을까 봐 → 4-16

- 방법: **시선으로 잇기** · 5초 · 3인칭 · 투샷
- 시작 프레임: `ep01_q4_she_fears_v6.png` / 끝 프레임: 없음
- 이음: 올라가는 손을 다음 컷이 받는다
- 대사·소리: 미안, 나… 손이, 얼—

```
Two-shot, camera locked. Her eyes stay on his hand, lips trembling on an unfinished apology. LAST SECOND: he follows her gaze down to his own hand and begins to lift it. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-16 멀쩡한 손 → 4-17

- 방법: **소리로 잇기** · 5초 · 3인칭 · 세라핀 어깨 너머
- 시작 프레임: `ep01_q5_elian_fine_v2.png` / 끝 프레임: 없음
- 이음: 고함에 눈이 복도 끝으로 튄다
- 대사·소리: 어? 시원하고 좋은데요. → 트루프!!

```
Medium close-up over her shoulder. FIRST SECOND: his hand comes up into frame. He turns it over, wiggles all five fingers, a last wisp of mist drifts off; he looks up at her with an easy lopsided smile and says something short. LAST SECOND: a roar echoes from far down the corridor; his smile freezes and his eyes snap past the camera toward the sound. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 4-17 큰일 났다, 그리고 텅 빈 복도 → 5-1

- 방법: **이어 찍기** · 5초 · 3인칭 · 와이드로 물러남
- 시작 프레임: `ep01_q6_uh_oh_v3.png` / 끝 프레임: `ep01_q7_left_alone_v3.png`
- 이음: 그가 사라진 자리에 고요가 남는다
- 대사·소리: 12시 되기 전엔 창문 열어 주세요! → 정적

```
Wide shot in the corridor, camera locked, the gold door frame on the LEFT. FIRST SECOND: comic oh-no grimace; he runs toward us and past the camera on the right, looking back at her over his shoulder, waving hurriedly and shouting something, tools clattering, and leaves the frame. The camera does not move. LAST TWO SECONDS: the corridor is empty and silent; she stands alone beside her doorway, and her eyes lower from where he went to the glowing bird in her hands. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 5-1 덩그러니, 그리고 싱긋 → 5-2

- 방법: **이어 찍기** · 5초 · 3인칭 · 와이드 → 클로즈업
- 시작 프레임: `ep01_q7_left_alone_v3.png` / 끝 프레임: `ep01_q8_bird_trills_smile_v2.png`
- 이음: 긴 복도를 가로질러 얼굴까지 다가간다
- 대사·소리: …도도야? → 뽀로로~

```
FIRST SECOND: wide, silence, she stands alone beside her doorway on the left. Her lips move: she whispers its name for the first time. The camera glides slowly along the corridor in to a close-up of her. The bird hops onto her finger, wings folded, and trills. LAST SECOND: her still damp eyes narrow and a small playful grin breaks out, eyes on the bird. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 5-2 웃음에서 문 안으로 → 5-3

- 방법: **동작으로 잇기** · 5초 · 3인칭 · 클로즈업
- 시작 프레임: `ep01_q8_bird_trills_smile_v2.png` / 끝 프레임: 없음
- 이음: 문이 닫히며 화면이 까매지고, 얼어붙은 방에서 열린다
- 대사·소리: 문 닫힘 → 바사삭

```
Close-up. She laughs without a sound and presses her forehead to the bird. LAST SECOND: she turns and walks through the doorway on the left into the dark room; her dark navy back fills and wipes the whole frame to black, the single walnut door closing. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake. The only door in the scene is the single tall rectangular walnut door with a gold frame and raised stone sill shown in the frames; no other door, no arched door, no double doors, no stairs; the architecture never changes.
```

## 5-3 얼어붙은 침대 → 5-4

- 방법: **동작으로 잇기** · 5초 · 3인칭 · 하이 와이드
- 시작 프레임: `ep01_q9_frozen_bed_v3.png` / 끝 프레임: 없음
- 이음: 주황빛 쪽을 본다 → 난로
- 대사·소리: 바사삭, 숨

```
High wide shot, slow descending crane out of darkness. She falls back onto the frozen bed; frost cracks softly under her; her breath is a small cloud. Completely used to it, she lifts the bird above her chest; its amber glow melts a tiny circle in the frost. LAST SECOND: she notices snow settling on its wings, sits up and cups it, looking toward an orange glow at the lower left. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## 5-4 난로 곁, 그리고 밤하늘 → 5-5

- 방법: **이어 찍기** · 5초 · 3인칭 → 창밖 공중
- 시작 프레임: `ep01_q10_by_the_stove_v3.png` / 끝 프레임: `ep01_s5_sky_end_v1.png`
- 이음: 창밖으로 빠져나가 첫 장면의 하늘로 돌아온다
- 대사·소리: 넌 따뜻한 데서 자. → 시계탑 종

```
FIRST SECOND: she sets the bird on the folded blanket by the stove and draws her hands back from the fire. The bird looks up at her. The camera pulls back slowly past the frozen bed, through the slightly open icy window and out into the snowy night, farther and farther. LAST SECOND: extreme wide aerial view, the whole palace dark except one small amber window high in the tallest tower. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

## 5-5 불 켜진 창 하나 (엔딩) → 끝

- 방법: **동작으로 잇기** · 5초 · 3인칭 · 익스트림 와이드
- 시작 프레임: `ep01_s5_sky_end_v1.png` / 끝 프레임: 없음
- 이음: 검은 화면. 2화로
- 대사·소리: 종소리 한 번

```
Extreme wide aerial, almost still, snow falling. The single amber window flickers once, like a heartbeat. LAST TWO SECONDS: a clock tower hand moves toward midnight; hold, then slow fade to black. Keep faces, hair, hair ornament and outfits exactly the same as in the frames. Semi-realistic 2.5D anime-influenced style. No text, no camera shake.
```

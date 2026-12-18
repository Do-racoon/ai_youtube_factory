# 1화 영상 생성 대기열 (매일 아침 에이전트용)

- 도구: Google Flow (https://flow.google.com), 프로젝트 "12월 18 - 10:57" (https://flow.google.com/project/8eaa9700-6d81-45f9-a5a0-81034904e7b9)
- 설정: 동영상 · 프레임 모드 · 9:16 · Omni 1.2 Flash · 720p · 5초 · x1 = 15크레딧. 무료는 하루 50크레딧이라 **하루 3개**.
- 키프레임 위치: `https://raw.githubusercontent.com/Do-racoon/ai_youtube_factory/main/assets/keyframes/<파일명>`
- 규칙: `보류`는 건너뛴다. 위에서부터 `대기` 상태인 줄을 순서대로 처리한다. 처리 후 상태를 `완료 (날짜, 한 줄 평가)` 또는 `실패 (이유)`로 고친다.
- 프롬프트 공통 꼬리말: `Keep faces, hair and outfits exactly the same. No blush. Subtle natural motion, no camera shake. Semi-realistic 2.5D anime-influenced style.`
- 새는 살아 있는 새처럼: 짧고 빠른 고개 꺾기, 갸웃, 콕콕 쪼기, 깃털 털기, 폴짝 뛰기.

| 순서 | 컷 | 시작 프레임 | 끝 프레임 | 프롬프트 | 상태 |
| --- | --- | --- | --- | --- | --- |
| 1 | P3 창턱 착지 | ep01_p3_sill_landing_v1.png | - | Medium shot from outside, camera locked. The small brass clockwork finch lands on the snowy sill with a little hop, shakes snow off its wings, then does two quick sharp head jerks left and right, like a real bird. Behind the frosted glass the woman stays still, chin on hand. | 대기 |
| 2 | P4 고개·콕콕 | ep01_p4_peck_headturn_v1.png | - | Extreme close-up, camera locked. The bird snaps its head sideways in quick jerky bird motions, tilts its head to look at the camera with one eye, then pecks the snow twice, tiny snow crystals flicking up. The small gear at its neck ticks as it turns. Lively, natural bird behavior. | 대기 |
| 3 | P5 유리 톡톡 | ep01_p5_tap_glass_v1.png | - | Close-up from inside, camera locked. The bird leans in and taps its beak on the frosted glass three times, tap tap tap, each tap clearing a tiny spot in the frost; it tilts its head and peeks in with one green eye. Her hand in the foreground twitches. | 대기 |
| 4 | P6 창 열기 → P7 | ep01_p6_open_window_v1.png | ep01_s1d_window_bird_v1.png | Medium shot, camera locked then slow push-in. She hesitates, then unlatches and pushes the window open. Cold wind and snow swirl in and lift her hair. The bird hops through the gap onto the inner sill, fluffs its feathers and tilts its head up at her; she leans on the sill, chin on hand, and a very small soft smile appears. | 대기 |
| 5 | P1→P2 하늘에서 외벽으로 | ep01_s1a_sky_bird_v1.png | ep01_p2_wall_flight_v1.png | Aerial follow shot. The small slim brass clockwork finch glides down through falling snow, flaps twice, banks sharply and flies up along the palace wall past golden windows, its little head turning left and right as it flies. Smooth continuous camera, no cuts. | 대기 |
| 6 | S2 손 위의 새 | ep01_s2_hands_bird_v1.png | - | Extreme close-up, camera locked. Her bare hands gently cup the warm brass bird; where it touches her fingers, the white frost slowly melts into tiny droplets. The bird tilts its head and fluffs its feathers; amber light glows between its gears. | 대기 |
| 7 | S2 외로운 방 | ep01_s2_lonely_wide_v1.png | - | Wide shot, high angle, very slow pull-out. She sits small and alone by the tall window with the bird in her lap; frost slowly spreads across the window panes and the floor; far below, blurred dancers turn in the golden ballroom. | 대기 |
| 8 | S3 하인 계단 | ep01_s3_stairs_sneak_v1.png | - | Wide shot, low angle, slow follow. She comes down the narrow spiral stairs carefully in her hooded cloak, holding the bird to her chest; each step she leaves glints with a small frost footprint. The bird peeks out from her hands and turns its head. | 보류 (2026-12-18 대본 변경으로 컷 없어짐, 만들지 말 것) |
| 9 | S4 복도 마주침 | ep01_s4_corridor_meet_v1.png | - | Over-the-shoulder, camera locked. The young inventor runs around the corner and stops short, catching his breath, surprised, then breaks into a relieved grin and points at the bird. | 보류 (2026-12-18 대본 변경으로 컷 없어짐, 만들지 말 것) |
| 10 | S4 바닥 서리 | ep01_s4_frost_crack_v1.png | - | Insert, floor level, camera locked. Sharp white frost bursts outward from under her boot across the stone floor in branching lines, stopping just short of the worn work boots. Matte white frost, not glowing, not lightning. | 보류 (2026-12-18 대본 변경으로 컷 없어짐, 만들지 말 것) |
| 11 | S4 "손이 많이 차시네요" | ep01_s4_elian_kind_v1.png | - | Medium shot facing him, camera locked. He looks down at her frost-white hands, his surprised face softens into a warm crooked smile, he rubs the back of his neck and speaks gently. | 보류 (2026-12-18 대본 변경으로 컷 없어짐, 만들지 말 것) |
| 12 | S5 "…내일?" | ep01_s5_tomorrow_v1.png | - | Close-up, high angle, very slow pull-out. Alone in the corridor she looks down at the bird in her hands, stunned and quietly hopeful; the frost around her boots melts into droplets; the bird tilts its head up at her. | 보류 (2026-12-18 대본 변경으로 컷 없어짐, 만들지 말 것) |
| 13 | S4 낚아채기 1/2 (새 폴짝) | ep01_s4_snatch_v1.png | - | Medium two-shot, side view, camera locked. The bird suddenly hops out of her hands toward the inventor's open palm; her eyes widen. | 보류 (2026-12-18 대본 변경으로 컷 없어짐, 만들지 말 것) |
| 14 | S4 실언 클로즈업 | ep01_s0_cold_open_v3.png | - | Close-up over his blurred shoulder, very slow push-in. Her lips move coldly as she says one short line, face composed and proud, but her large eyes follow his every small movement. Near the end, delicate matte-white frost crystals form along the silver embroidery of her collar. | 보류 (2026-12-18 대본 변경으로 컷 없어짐, 만들지 말 것) |

## 완료 기록

(에이전트가 여기에 날짜별로 한 줄씩 추가)

# 1화 프롤로그 · 카메라 감독판 (3인칭 → 1인칭 → 3인칭)

2026-12-23. Kling은 5초 한 컷에 60크레딧(Kling 4.5 Preview)이라 보유 6크레딧으로는 못 만듦 → Google Flow 아침 대기열 맨 위(0-1~0-3)에 넣음.

## 시선 설계
| 컷 | 카메라 | 시선 |
|---|---|---|
| A 5초 | 익스트림 와이드 공중(24mm) → 새 뒤 3/4에서 추격 → 날개 사이로 넘어가 새의 눈이 됨 | 도도 → 탑의 불 켜진 창 하나. 그 창이 처음부터 끝까지 화면의 중심 |
| B 5초 | 새 시점 급강하 → 창턱 직전 카메라가 새에서 빠져 90° 돌아 창턱 높이 옆모습(35mm) | 그녀는 아래 연회장을 봄(새를 모름). 도도는 착지하며 옆눈으로 유리 너머 그녀를 봄 |
| C 8초 | 창턱 높이 미디엄 → 천천히 다가가 클로즈업, 얕은 심도 | 도도 → 그녀(그녀는 못 봄) → 콕 → 다시 그녀 → 톡톡톡 → 초점이 그녀 얼굴로 넘어가며(랙 포커스) 그녀가 눈을 들어 도도와 눈이 마주침 |

화면 방향: 도도 왼쪽, 그녀 오른쪽 (이후 P6·P7과 맞춤).

## 프롬프트
**A** (시작 `ep01_s1a_sky_bird_v1.png`, 끝 `ep01_p2b_pov_dodo_dive_v1_upscaled.png`)
```
Shot design: 3rd person to 1st person in ONE continuous move. Start: extreme wide aerial shot, 24mm lens, the small slim brass clockwork finch (eyes on the sides of its head, wind-up key on its back) small in the upper frame, gliding toward the glowing palace. The bird turns its head and fixes one eye on a single lone candle-lit window high in the tallest tower; that window is the focal point of the frame for the whole shot. The camera chases the bird from a 3/4 rear angle, accelerating, rises over its back between its beating brass wings and pushes forward into its eyes, so by the end we see exactly what the bird sees: diving down along the snowy palace wall straight toward that one lit window, brass wing tips flickering at the frame edges. Snow streaks past, motion blur, no cuts.
```
**B** (시작 `ep01_p2b_pov_dodo_dive_v1_upscaled.png`, 끝 `ep01_p3_sill_landing_v1.png`)
```
Shot design: 1st person to 3rd person in ONE continuous move. Start: the bird's point of view diving down the snowy palace wall; the one candle-lit arched window rushes closer and fills the center of the frame. Behind the frosted glass a silver-haired young woman sits alone, chin on her hand, eyes cast down toward the ballroom far below; she does NOT look at the bird. Just before the sill, the camera pulls back out of the bird's eyes and arcs 90 degrees to a side angle at sill height (35mm), revealing the slim brass finch flaring its wings, braking and landing on the snowy sill in profile, its head turned so one side eye looks through the glass at her. Snow puffs up. End: medium shot, bird on the LEFT of the sill in profile, her behind the glass on the RIGHT, still looking down. Smooth continuous move, no cuts.
```
**C** (시작 `ep01_p3_sill_landing_v1.png`, 끝 없음)
```
Shot design: 3rd person, gaze-driven. Medium shot at sill height, slow dolly-in to a close-up, shallow depth of field, focus on the bird. Gaze line: the bird watches her through the glass with one side eye, head tilted; she keeps looking down at the ballroom and does not notice. The bird jerks its head twice, looks down and pecks the snow once impatiently, looks back up at her, hops to the glass and taps it with its beak three times: tap, tap, tap, a little frost flaking off each time. On the third tap, rack focus from the bird to her face behind the frosted glass: she lifts her eyes from the ballroom and turns them toward the bird, and their eyes meet. Hold on the eye contact, camera locked at the end. Bird stays finch-shaped with eyes on the sides of its head, never an owl face.
```
네거티브(Kling용): `owl face, front-facing eyes, extra wings, extra legs, distorted bird, human hands, text, watermark, flicker, morphing castle, sudden cut`

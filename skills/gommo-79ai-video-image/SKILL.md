---
name: gommo-79ai-video-image
description: Tạo video (Veo 3.1, Kling, Hailuo, Seedance, Wan, Grok) + ảnh (Nano Banana, Seedream, Imagen) + TTS/nhạc qua API 79AI (api.gommo.net) — nền tảng aggregator AI của VN, rẻ hơn FAL. Dùng khi muốn tạo media giá rẻ, thay FAL, hoặc gọi Veo 3.1/Nano Banana miễn phí trong gói. Trigger 79ai, gommo, tạo video giá rẻ, thay fal.
version: 1.1.0
required_environment_variables:
  - name: GOMMO_TOKEN
    prompt: 79AI (gommo.net) access_token
    help: Lấy token từ tài khoản 79ai.net — đăng nhập web, mở DevTools > Network, copy access_token từ request. Mỗi thành viên dùng token riêng của mình.
    required_for: gọi API 79AI (tạo ảnh/video)
  - name: GOMMO_DOMAIN
    prompt: 79AI domain (mặc định 79ai.net)
    help: Để trống dùng mặc định 79ai.net. Chỉ đổi nếu 79AI cấp domain khác.
    required_for: auth 79AI (có default, thường không cần set)
metadata:
  hermes:
    tags: [media, video, image, 79ai, gommo, veo, nano-banana]
    category: media
---

# 79AI / gommo.net — API tạo video + ảnh + audio

Nền tảng aggregator AI của Việt Nam. Long CÓ gói "Starter (Video)" active (1.500 video/ngày + 1.500 ảnh/ngày, ~1tr/tháng). Veo 3.1 fast + Nano Banana Pro = MIỄN PHÍ trong gói.

## Auth & quirks (QUAN TRỌNG)
- Base URL `https://api.gommo.net`
- Auth gửi `access_token` + `domain` trong BODY (x-www-form-urlencoded), KHÔNG phải header.
- **domain = `79ai.net`** (không phải api.gommo.net, không có https://). Sai domain → "Cant access #1".
- **BẮT BUỘC User-Agent trình duyệt** (Mozilla/5.0...) nếu không Cloudflare chặn (error 1010).
- Async create → poll status → lấy URL.
- Token gửi ở biến `GOMMO_TOKEN` (mỗi người dùng token 79AI riêng của mình; KHÔNG commit token vào git/skill/script). Nếu token lỡ lộ → vào 79ai.net revoke/tạo lại.

## Endpoints chính
- `POST /ai/models` — list model. Param `type=video|image`. Response RẤT LỚN (145KB) → curl lưu file, đừng parse qua urllib script (chậm/timeout).
- `POST /ai/create-video` — tạo video. Params BẮT BUỘC `model`, `mode`, `duration`, `ratio` (dạng `16:9` DẤU HAI CHẤM cho video — KHÁC image dùng `16_9` gạch dưới), `resolution`, `prompt`, `privacy=PRIVATE`. Trả `videoInfo.id_base`.
- IMAGE-TO-VIDEO (đã test OK session này): truyền thêm `base64Image` (base64 ảnh start, không prefix) → Veo 3.1 animate ảnh đã duyệt, giữ nhân vật đồng nhất (KHÔNG text-to-video). gommo_generate.py `video --image <file.png>` tự đọc→base64. Prompt mô tả chuyển động nhẹ; tránh chuyển động lớn (chạy/đổi tư thế mạnh) vì dễ morphing chân → dùng "sits still, gently turns head, minimal movement, static camera".
- `POST /ai/video` — poll status. Param `id` hoặc `id_base`. Response có `videoInfo.status`, `percent`, `video_url`. (Đáng tin hơn: dùng `POST /ai/videos` list limit=5, tìm id_base khớp, status MEDIA_GENERATION_STATUS_SUCCESSFUL, url `https://ai-cdn.gommo.net/ai/videos/.../<id>.mp4` — nhớ tải với UA.)
- `POST /ai/generateImage` — tạo ảnh. Params BẮT BUỘC `model`, `prompt`, `action_type=create` (giá trị khác đều "không hợp lệ"), `ratio` (dạng gạch dưới `16_9`/`9_16`/`1_1`, KHÔNG phải `16:9`), `privacy=PRIVATE`. Với Nano Banana Pro nay BẮT BUỘC thêm `resolution` (1k/2k/4k/8k/10k/12k — thiếu → error 600) VÀ `mode` (vip/vip2/vip3/standard/relaxed — thiếu → error 600 "Thiếu tùy chọn bắt buộc mode"; dùng resolution=2k + mode=standard). Trả `imageInfo.id_base`.
- POLL ẢNH: đừng dùng /ai/image (trả None thất thường). Dùng `POST /ai/images` (list, param limit=3) → tìm row có id_base khớp → status SUCCESS → url dạng `https://ai-cdn.gommo.net/ai/images/.../<id>.png`.
- **TẢI FILE ẢNH/VIDEO cũng CẦN User-Agent trình duyệt.** CDN ai-cdn.gommo.net cũng sau Cloudflare — `urlopen(url)` trần → HTTP 403 Forbidden. Phải Request(url, headers={'User-Agent': UA}). Lỗi này xảy ra SAU khi ảnh render xong (create + poll OK nhưng download fail) → ảnh vẫn có trên server, lấy lại URL từ /ai/images và tải với UA.
- ⚠️ Nano Banana Pro (server google_veo) CHẬM ~2-3 phút/ảnh. Khi 79AI quá tải trả "NOT_RESOURCES". Model nhẹ hơn: google_image_gen_3_5 (Imagen4, giá 50).
- ⚠️ TẢI FILE từ CDN (ai-cdn.gommo.net) CŨNG cần User-Agent trình duyệt (thiếu UA → HTTP 403 Forbidden). Hàm download phải set UA header.
- ⚠️ generateImage nhận REFERENCE IMAGE qua param `base64Image` (base64 không prefix). Base64 lớn (2-3MB) KHÔNG truyền qua curl command line được ("Argument list too long") → phải POST bằng Python urllib (đọc file→base64→urlencode body). gommo_generate.py --ref <file.png> làm việc này.
- ⚠️ GPT Image 2 (imagegen_2_0) cần params model+action_type=create+ratio+resolution(1k/2k/4k)+mode(low/medium/high), NHƯNG giá 500 → "không đủ Credit" nếu gói chỉ có model FREE. Chỉ model price=0 (Nano Banana Pro, Seedream 5, Kling 3.0 Omni, Veo 3.1 fast) chạy free trong gói Starter của Long.

## Model VIDEO (field `model` = tên API, KHÔNG dùng id_base)
| model | tên | giá credit | modes | durations |
|-------|-----|---|---|---|
| veo_3_1 | VEO 3.1 | fast 720p/1080p=0 (trong gói), lite 720p=800, quality=6000-8000 | fast/lite/quality | 4,6,8s. res 720p/1080p/4k |
| kling_video_2_5 | Kling 2.5 | relax 5s=800 | relax/standard/professional | 5,10s |
| hailuo_2_3 | Hailuo 2.3 | relax 720p 6s=800, fast=1500 | relax/fast/quality | 6,10s |
| wan_2_2 | Wan 2.2 Animate | relax 480p=100/s | relax/fast | per_second |
| grok_video_heavy | Grok Video | 700 | normal/crazy/spicy/custom | 6,10s |
| seedance_20_mini | Seedance 2.0 Mini | 720p 8s=9500 | business_mini | 4-15s |

## Model IMAGE (field `model`)
| model | tên | giá |
|-------|-----|---|
| google_image_gen_banana_pro | Nano Banana Pro | 0 (trong gói) |
| google_image_gen_banana | Nano Banana | 200 |
| google_image_gen_banana_pro_cheap | Nano Banana Pro x Cheap | 150 |
| google_image_gen_3_5 | Imagen 4 | 50 |
| google_image_gen_4_5 | Imagen 4.5 | 70 |
| z_image | Z-Image | 100 |
| seedream_5_0 | Seedream 5 | 0 |

## Script sẵn có
Script đi kèm skill: `scripts/gommo_generate.py` (thư mục con của chính skill này — portable, chạy được trên mọi máy). Chạy bằng Python 3.10+.

**Setup 1 lần (mỗi thành viên tự làm — token riêng của mình):**
```bash
export GOMMO_TOKEN="<access_token-79ai-cua-ban>"   # BẮT BUỘC — lấy từ 79ai.net (DevTools > Network)
# export GOMMO_DOMAIN="79ai.net"                    # tùy chọn, mặc định đã là 79ai.net
```
> 💡 Khi load skill này trong CLI, Hermes sẽ tự hỏi `GOMMO_TOKEN` nếu chưa set (khai báo ở `required_environment_variables`). Env này tự pass-through vào `terminal`/`execute_code` nên script dùng `$GOMMO_TOKEN` trực tiếp.

**Chọn Python (cross-machine — dùng cái nào có sẵn):**
```bash
# Ưu tiên python3; nếu máy không có, thử python. Trên máy Long: Python 3.12 ở
# C:/Users/helpd/AppData/Local/Programs/Python/Python312/python.exe (python trần = Py2.7, KHÔNG dùng).
PY="$(command -v python3 || command -v python)"
# Máy Long override: PY="C:/Users/helpd/AppData/Local/Programs/Python/Python312/python.exe"

# Đường dẫn script = ngay trong skill (thay <SKILL_DIR> = thư mục skill này)
SCRIPT="$(dirname "$0")/scripts/gommo_generate.py"   # khi gọi từ trong skill dir
```

**Lệnh dùng (chạy từ thư mục skill, hoặc trỏ full path tới scripts/gommo_generate.py):**
```bash
"$PY" scripts/gommo_generate.py list-models --type video
"$PY" scripts/gommo_generate.py video "prompt" --model veo_3_1 --mode fast --duration 8 --resolution 720p --ratio 16:9 -o out.mp4
"$PY" scripts/gommo_generate.py image "prompt" --model google_image_gen_banana_pro -o out.png
"$PY" scripts/gommo_generate.py image "prompt" --ref start.png -o out.png     # ảnh reference (giữ nhân vật)
"$PY" scripts/gommo_generate.py video "prompt" --image start.png -o out.mp4   # image-to-video (Veo giữ nhân vật)
```

## Curl trực tiếp (khi script lỗi / debug)
```bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0 Safari/537.36"
curl -s -X POST "https://api.gommo.net/ai/create-video" -H "User-Agent: $UA" \
  --data-urlencode "access_token=$TOKEN" --data-urlencode "domain=79ai.net" \
  --data-urlencode "model=veo_3_1" --data-urlencode "mode=fast" \
  --data-urlencode "duration=8" --data-urlencode "ratio=16:9" --data-urlencode "resolution=720p" \
  --data-urlencode "privacy=PRIVATE" --data-urlencode "prompt=..."
```

## Credit/quota semantics (QUAN TRỌNG — quyết định model dùng được)
- Gói "Starter Video" của Long CHỈ miễn phí các model có **price=0** (Nano Banana Pro, Veo 3.1 fast, Seedream 5, Kling 3.0 Omni). Đây là các model NÊN mặc định dùng.
- Model có giá >0 (GPT Image 2=500, Imagen 4=50, Nano Banana Pro x Cheap=150...) cần **credit lẻ**; nếu tài khoản hết credit → API trả `"Bạn không đủ Credit để thực hiện giao dịch"`. KHÔNG phải lỗi param — là hết credit. Chỉ đổi sang model price=0 hoặc bảo Long nạp credit.
- GPT Image 2 (imagegen_2_0) nếu có credit: cần thêm `mode` (low/medium/high) + `resolution` (1k/2k/4k...) ngoài action_type/ratio.

## Reference image (đồng nhất nhân vật — QUAN TRỌNG)
- generateImage nhận ảnh reference qua param `base64Image` (base64 KHÔNG prefix `data:...`). Nano Banana Pro giữ đúng nhân vật gốc → dùng để giữ chó/nhân vật đồng nhất qua nhiều cảnh.
- **KHÔNG truyền base64 qua curl command line** (ảnh vài MB → base64 ~3M ký tự → bash "Argument list too long"). Phải POST qua Python urllib (đọc file → base64 → urlencode body → urlopen). Script gommo_generate.py `--ref <file.png>` làm việc này (tự đọc file → base64).
- Prompt reference nên nhấn "EXACT same character, same fur color, same size, NOT adult/NOT 2D..." vì model dễ drift tuổi/kích thước/phong cách.

## Chia sẻ skill này cho team (Portability — ĐÃ ĐÓNG GÓI xong v1.1.0)
Skill này ĐÃ được làm sạch để share cho Hermes của thành viên khác. Các blocker portability đã fix:
1. ✅ **Script đã nằm TRONG skill:** `scripts/gommo_generate.py` (đi kèm khi `skills install`). KHÔNG còn phụ thuộc `C:\Users\helpd\cartoon-for-dogs-report\scripts\`. Mọi lệnh trong SKILL.md trỏ đường dẫn tương đối `scripts/gommo_generate.py`.
2. ✅ **Token là secret — không nhúng:** frontmatter khai `required_environment_variables: GOMMO_TOKEN` → Hermes tự hỏi mỗi thành viên nhập token riêng khi load (tự passthrough vào terminal/execute_code). Script đọc `os.environ["GOMMO_TOKEN"]`, không hardcode.
3. ✅ **Python cross-machine:** dùng `PY="$(command -v python3 || command -v python)"`, không hardcode Python312 path (chỉ ghi chú override cho máy Long).

Cách share (ưu tiên): **GitHub tap** cho team — Long `hermes skills publish skills/gommo-79ai-video-image --to github --repo <org>/hermes-skills`; thành viên `hermes skills tap add <org>/hermes-skills` rồi `hermes skills install <org>/hermes-skills/gommo-79ai-video-image`; update tập trung qua `hermes skills check && hermes skills update`. Cách nhẹ hơn: `external_dirs` (thư mục chung) hoặc zip thủ công (không có cơ chế update).

**Brain (model LLM) của teammate — ĐỘC LẬP với skill 79AI:** skill này gọi thẳng api.gommo.net qua script, KHÔNG đi qua LLM nào → dùng được với bất kỳ model brain nào. Câu "teammate có cần 9Router không?" = KHÔNG bắt buộc. 9Router (github.com/decolua/9router, `npm i -g 9router`, expose localhost:20128/v1, OpenAI+Anthropic-compatible, auto-fallback Claude/GPT/free) chỉ là 1 lựa chọn brain. Nếu máy teammate đã dùng Claude trực tiếp (`hermes model` → Anthropic → key) thì KHÔNG cần 9Router. Nếu team muốn né rate-limit + xài model free → mỗi người tự cài 9Router RIÊNG (giữ localhost:20128) rồi `hermes model` → Custom endpoint → base_url http://localhost:20128/v1, api_mode anthropic_messages, model cc/claude-opus-4-8. LƯU Ý: `localhost` chỉ đúng khi mỗi máy chạy 9Router riêng; dùng CHUNG 1 server 9Router → phải đổi sang IP thật của host. Checklist onboarding teammate mới: (1) cài Hermes Desktop; (2) brain: `hermes model` → Anthropic HOẶC cài+chạy 9Router rồi trỏ Custom endpoint; (3) `hermes skills install` skill 79AI; (4) set GOMMO_TOKEN riêng; (5) `hermes chat`. Chỉ `hermes chat` KHÔNG đủ — bắt buộc có bước brain (2).

## Pitfalls
- 🔴 TOKEN DÀI TRONG INLINE BASH BỊ CẮT (bài học 16/07/2026): GOMMO_TOKEN rất dài (~200 ký tự). Nhúng thẳng vào lệnh `terminal` inline (đặc biệt qua background=true / các lớp escape) hay bị TRUNCATE giữa chừng → bash báo `unexpected EOF while looking for matching '"'` / `syntax error: unexpected end of file` → tiến trình exit 1 KHÔNG chạy gì. FIX ổn định: viết token + logic vào 1 FILE script Python độc lập (`scripts/xxx.py`) rồi chạy `"$PY" scripts/xxx.py` — token nằm trong file, không qua command line. Các script loạt (make_*_videos.py, fix_*.py) đều theo pattern này và chạy ổn. Với lệnh test 1 phát thì dùng `"$PY" -c "..."` heredoc-free vẫn OK nếu ngắn, nhưng batch/regen → LUÔN dùng file script.
- Thiếu User-Agent → Cloudflare 1010. Sai domain → "Cant access #1". Thiếu resolution → error 600.
- **ID-parsing bug**: response create-video/generateImage chứa CẢ `modelInfo` (có key `id`) LẪN `videoInfo`/`imageInfo` (có `id_base` thật). ĐỪNG dùng hàm tìm-id đệ quy chung (sẽ bắt nhầm `modelInfo.id` = số nhỏ như 3 → poll sai → timeout). Lấy job id CHÍNH XÁC từ `imageInfo.id_base` / `videoInfo.id_base`.
- Không phải OpenAI-compatible → không cắm thẳng vào tool video_generate của Hermes; phải qua script gommo_generate.py.
- list-models response 145KB → curl -o file rồi parse, đừng in thẳng.
- endpoint account (/api/apps/go-mmo/ai/me) trả "Cant access" — dùng response create-video để xem balancesInfo/packageInfo thay thế.
- Nano Banana Pro chậm (2-3 phút) + đôi khi 79AI trả "NOT_RESOURCES" khi quá tải → chạy background + poll qua /ai/images, retry nếu NOT_RESOURCES.
- CONGESTION toàn hệ thống (giờ cao điểm): khi 79AI tải nặng, NHIỀU model cùng kẹt PENDING_ACTIVE/PROCESSING lâu (>5-6 phút, có lúc timeout) — KHÔNG phải lỗi 1 model. Đổi từ Nano Banana Pro sang Seedream 5 KHÔNG nhanh hơn vì cùng nghẽn hạ tầng. Cách xử lý: chạy background với max-wait cao (900s), kiên nhẫn poll; hoặc thử lại giờ thấp điểm (khuya/sáng sớm VN). Đừng kết luận "model X hỏng".\n- 🔴 SELF-INFLICTED CONGESTION (bài học 16/07/2026): DỒN nhiều batch video song song lên 79AI cùng lúc (vd 8 ảnh + 5-10 video một lượt) TỰ gây quá tải → video kẹt PENDING rồi chuyển status **LIMIT_TIME** (server hết giờ xử lý → HỦY, KHÔNG render, phải tạo lại). Fix: render TUẦN TỰ — 1 video/lần, poll tới SUCCESS + tải xong mới làm cái tiếp (script vòng for tuần tự, không chạy 3 background song song). Khi test 1 create-video thấy success:true/PENDING (79AI đã rảnh) thì mới push nhiều batch để render nhanh. Poll gặp status chứa LIMIT_TIME/FAIL → coi như hỏng, regen. Cho video-loạt: viết script Python idempotent (bỏ qua file đã có >100KB) chạy background + notify_on_complete; nếu 79AI nghẽn kéo dài, set cron mỗi 20-30 phút tạo lại tuần tự.
- So với FAL 79AI rẻ hơn nhiều cho Long. Long đã yêu cầu CHỈ dùng 79AI, BỎ FAL (FAL hết balance).
- **KLING image-to-video KHÓ tích hợp qua API**: kling_video_2_5 (và các bản Kling) BẮT BUỘC ảnh reference (không text-to-video được) nhưng KHÔNG nhận qua base64Image/image_url/images/references/startImage/start_frame/input_image/image_id... (đã thử 13+ tên field → đều báo "Model Kling yêu cầu tối thiểu 1 ảnh tham chiếu"). Upload ảnh qua `POST /ai/image-upload` (params data=base64, file_name, size → trả imageInfo.id_base + url ai-cdn) chạy OK nhưng truyền url/id vào create-video vẫn không đủ. Cơ chế reference của Kling đặc thù (có thể qua configs JSON/workflow) và 79AI KHÔNG public docs. → Muốn dùng Kling: bảo Long mở web 79ai.net + DevTools Network, tạo 1 video Kling, copy request tới create-video để lấy đúng field. Nếu không: DÙNG Veo 3.1 (base64Image trực tiếp, đã hoạt động ổn) cho image-to-video.

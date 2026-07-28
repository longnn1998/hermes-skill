# hermes-skill

Bộ skill dùng chung cho **Hermes Agent** của team — chuyên sản xuất nội dung **"Cartoon for Dogs" / dog-TV** (hoạt hình Pixar 3D cho chó xem) bằng AI.

> Repo này là một **Hermes skill tap** — thêm một lần rồi cài bất kỳ skill nào bên trong.

---

## 📦 Skills

| Skill | Phiên bản | Mô tả |
|-------|-----------|-------|
| [`gommo-79ai-video-image`](skills/gommo-79ai-video-image/) | 1.1.0 | **Lớp tạo media** qua API 79AI (api.gommo.net) — aggregator AI của VN, rẻ hơn FAL. Tạo video (Veo 3.1, Kling, Hailuo, Seedance, Wan, Grok), ảnh (Nano Banana, Seedream, Imagen) và TTS/nhạc. Cần env `GOMMO_TOKEN` riêng của mỗi người. |
| [`pawtopia-video-produce`](skills/pawtopia-video-produce/) | 2.0.0 | **Pipeline sản xuất footage hoàn chỉnh** cho series 2 chú chó (Goldie 🟡 vòng đỏ + Shep 🔵 vòng xanh). Character bible → storyboard → tạo ảnh → video (image-to-video) → QC → ghép. Đúc kết nhiều bài học đã kiểm chứng thực tế. |

Hai skill **bổ trợ nhau**: `gommo-79ai-video-image` là *engine kỹ thuật* gọi API; `pawtopia-video-produce` là *quy trình sáng tạo + nhân vật* dùng engine đó để làm ra footage.

---

## 🐕 pawtopia-video-produce — chi tiết

Sản xuất footage **"cartoon for dogs"**: cảnh hoạt hình Pixar 3D với dàn nhân vật nhất quán, thiết kế để chó (và chủ) xem thư giãn/giải trí.

**Pipeline 10 bước (Production Flow v2):**

```
0. Chốt Character Reference Sheet (nhân vật chuẩn)  ← khóa tỉ lệ xuyên cảnh
1. Storyboard (đánh dấu số nhân vật mỗi cảnh)
2. Tạo ảnh THEO TIER: A (1 chó) → B (2 chó) → C (phức tạp/crowd)
3. AI review ảnh (≥4/5, contact sheet theo tier)
4. 🚦 CỔNG NGƯỜI-DUYỆT #1 (ảnh) — bắt buộc dừng
5. Tạo video (image-to-video, VEO 3.1)
6. AI review video (trích frame — mật độ theo độ phức tạp hành động)
7. 🚦 CỔNG NGƯỜI-DUYỆT #2 (video) — bắt buộc dừng trước khi ghép
8. Ghép footage (ffmpeg concat + nhạc nền + fade)
9. Report (chi phí, số lần tạo lại, thời gian, prompt, bảng cảnh fail)
```

**Bài học kỹ thuật đã kiểm chứng (nằm trong SKILL.md §8–10):**

| Vấn đề | Giải pháp đã test |
|--------|-------------------|
| Kích thước nhân vật **sai giữa các cảnh** | Dùng 1 **Character Reference Sheet** làm `subjects` cho Nano Banana Pro + câu "scale-lock" (chó TRƯỞNG THÀNH, không phải cún con) |
| Kích thước **trôi trong 1 clip** (phình/co) | **Camera-lock** + micro-motion — VEO không có mesh 3D bền nên biên độ càng nhỏ càng ổn định |
| 2 chó tiếp xúc bị **dính thân / mọc chi** | **Depth-staging** (1 con trước / 1 con sau → che khuất thay vì hòa) — tự nhiên hơn cả giữ-khoảng-cách |
| Footage **quá tĩnh, nhàm chán** | Trộn ~70% cảnh êm (camera-lock) + ~30% cảnh chơi đùa "vồ + đóng-mở khoảng cách" (A4-style) |
| Cảnh động **fail liên tục** | **Circuit breaker**: fail 3× → đổi chiến thuật (Ken Burns từ ảnh tĩnh đã duyệt), fail 5× → escalate |
| Thú nhỏ (sóc/vẹt/vịt) **morph** | Cho lớn/chậm/tĩnh, hoặc Ken Burns — VEO khó giữ nhân vật phụ nhỏ |
| QC hành động phức tạp | Trích **8 frame** (không phải 3) — 3-frame cho pass giả với chuyển động nhanh |

**Scripts kèm theo:**
- `scripts/gommo_mcp.py` — client MCP HTTP/JSON-RPC gọi thẳng endpoint 79AI (có fix Cloudflare `User-Agent: node`).
- `scripts/scene_keyframes_with_ref.py` — tạo keyframe nhiều cảnh với subject-reference để khóa tỉ lệ nhân vật.

---

## 🎬 gommo-79ai-video-image — chi tiết

Lớp gọi API 79AI trực tiếp (dùng khi muốn tạo media giá rẻ, thay FAL, hoặc gọi Veo 3.1 / Nano Banana miễn phí trong gói).

- **Video:** Veo 3.1, Kling, Hailuo, Seedance, Wan, Grok
- **Ảnh:** Nano Banana (Pro), Seedream, Imagen
- **Khác:** TTS / nhạc
- `scripts/gommo_generate.py` — helper tạo ảnh/video qua API.

---

## 📁 Cấu trúc

```
hermes-skill/
└── skills/
    ├── gommo-79ai-video-image/        # engine tạo media qua API 79AI
    │   ├── SKILL.md
    │   └── scripts/gommo_generate.py
    └── pawtopia-video-produce/         # pipeline sản xuất footage cartoon-for-dogs
        ├── SKILL.md
        └── scripts/
            ├── gommo_mcp.py
            └── scene_keyframes_with_ref.py
```

---

## 🚀 Cài đặt

```bash
# 1) Thêm repo này làm nguồn skill (chỉ 1 lần)
hermes skills tap add longnn1998/hermes-skill

# 2) Cài skill engine 79AI
hermes skills install longnn1998/hermes-skill/gommo-79ai-video-image

# 3) Cài skill pipeline pawtopia (cartoon for dogs)
hermes skills install longnn1998/hermes-skill/pawtopia-video-produce

# 4) Set token 79AI riêng của bạn
#    (lấy từ 79ai.net > đăng nhập > DevTools > Network > copy access_token)
export GOMMO_TOKEN="<token-cua-ban>"
```

## 🔄 Cập nhật

```bash
hermes skills check      # kiểm tra có bản mới không
hermes skills update     # cập nhật tất cả skill đã cài
```

---

## ⚠️ Lưu ý bảo mật

- **KHÔNG commit token / API key** vào repo này. Token 79AI là secret — mỗi người dùng token riêng qua env `GOMMO_TOKEN`.
- Các script trong repo đọc token từ **env / config lúc runtime**, không hardcode.
- CDN của 79AI **chỉ lưu ~7 ngày** — tải asset về máy ngay sau khi tạo.

# hermes-skill

Bộ skill dùng chung cho Hermes Agent của team (Cartoon for Dogs / dog-TV).

## Skills

| Skill | Mô tả |
|-------|-------|
| `gommo-79ai-video-image` | Tạo ảnh (Nano Banana...) + video (Veo 3.1...) qua API 79AI (api.gommo.net). Cần env `GOMMO_TOKEN` riêng của mỗi người. |
| `pawtopia-video-produce` | Pipeline sản xuất footage "cartoon for dogs" (Pixar 3D) hoàn chỉnh: character bible (Goldie + Shep), art direction, storyboard → tạo ảnh theo tier → video (VEO 3.1 image-to-video) → QC frame-extract → ghép. Đúc kết nhiều bài học đã kiểm chứng: khóa tỉ lệ nhân vật xuyên cảnh (subject-reference), camera-lock chống trôi kích thước, depth-staging cho cảnh 2 chó, cân bằng hành động vs ổn định, circuit breaker + Ken Burns, 2 cổng người-duyệt. |

## Cấu trúc

```
hermes-skill/
└── skills/
    ├── gommo-79ai-video-image/     # skill nằm trong skills/ (chuẩn Hermes tap)
    │   ├── SKILL.md
    │   └── scripts/gommo_generate.py
    └── pawtopia-video-produce/     # pipeline sản xuất footage cartoon-for-dogs
        ├── SKILL.md
        └── scripts/
```

## Cài đặt

```bash
# Thêm repo này làm nguồn skill (1 lần)
hermes skills tap add longnn1998/hermes-skill

# Cài skill 79AI
hermes skills install longnn1998/hermes-skill/gommo-79ai-video-image

# Cài skill pipeline pawtopia (cartoon for dogs)
hermes skills install longnn1998/hermes-skill/pawtopia-video-produce

# Set token 79AI riêng của bạn (lấy từ 79ai.net > DevTools > Network > access_token)
export GOMMO_TOKEN="<token-cua-ban>"
```

## Cập nhật

```bash
hermes skills check      # kiểm tra có bản mới không
hermes skills update     # cập nhật
```

## ⚠️ Lưu ý bảo mật

- KHÔNG commit token / API key vào repo này. Token 79AI là secret — mỗi người dùng token riêng qua env `GOMMO_TOKEN`.

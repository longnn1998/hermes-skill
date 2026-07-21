# hermes-skill

Bộ skill dùng chung cho Hermes Agent của team (Cartoon for Dogs / dog-TV).

## Skills

| Skill | Mô tả |
|-------|-------|
| `gommo-79ai-video-image` | Tạo ảnh (Nano Banana...) + video (Veo 3.1...) qua API 79AI (api.gommo.net). Cần env `GOMMO_TOKEN` riêng của mỗi người. |

## Cấu trúc

```
hermes-skill/
└── skills/
    └── gommo-79ai-video-image/     # skill nằm trong skills/ (chuẩn Hermes tap)
        ├── SKILL.md
        └── scripts/gommo_generate.py
```

## Cài đặt

```bash
# Thêm repo này làm nguồn skill (1 lần)
hermes skills tap add longnn1998/hermes-skill

# Cài skill 79AI
hermes skills install longnn1998/hermes-skill/gommo-79ai-video-image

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

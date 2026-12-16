# CTF Writeups

Kho lưu trữ writeups, exploit scripts và ghi chú học tập từ các giải đấu CTF (WannaGame, CTFtime, ...) và các nền tảng thực hành (PortSwigger Web Security Academy, PicoCTF, Hack The Box).

---

## Competitions & Practice Index

| Năm / Nền tảng | Giải đấu / Chủ đề | Categories | Số bài | Thư mục | Trạng thái |
| :--- | :--- | :--- | :---: | :--- | :--- |
| 2026 | **UIT Wanna Freshman 2026** | Web | 2 | [Wanna_Freshman_2026](./Wanna_Freshman_2026/README.md) | Done |
| Practice | **PortSwigger Web Security Academy** | Web Security (30 topics) | 1+ | [Portswigger](./Portswigger/README.md) | In Progress |
| Practice | **CTFtime Archive** | Mixed | 0 | [CTF_times](./CTF_times/) | Planned |

---

## Cấu trúc thư mục chuẩn

```text
ctf-writeups/
├── README.md                          # Trang chủ repo + chuẩn writeup
├── <Event_Name_YYYY>/                 # Thư mục theo từng giải CTF
│   ├── README.md                      # Thông tin giải + bảng tổng hợp challenges
│   └── <Challenge_Name>/
│       ├── Solve/                     # Chỉ chứa nội dung publish (writeup + ảnh + exploit)
│       │   ├── writeup.md             # Writeup chính (có YAML frontmatter)
│       │   ├── image.png              # Ảnh minh họa (link tương đối)
│       │   └── exploit.py             # (Optional) Script khai thác sạch
│       └── ...                        # Source đề, Dockerfile, .zip/.tar (không đẩy lên blog)
└── Portswigger/                       # Thực hành theo chuyên đề
    ├── README.md
    ├── TEMPLATE-writeup.md
    └── <Topic>/<NN-lab-slug>/writeup.md
```

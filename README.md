# 小宇宙转md

小宇宙播客 → 字幕文本 + 元数据（不下载音频）

## 安装

```bash
pip install xyz-dl
```

然后登录小宇宙账号：

```bash
xyz-dl login
```

## 用法

```bash
# 下载全部集数的字幕
python download_podcast.py https://www.xiaoyuzhoufm.com/podcast/<播客ID>

# 只要最近5集
python download_podcast.py https://... --max 5

# 带时间轴字幕（SRT格式）
python download_podcast.py https://... --format srt

# 两种字幕都要
python download_podcast.py https://... --format both

# 指定输出目录
python download_podcast.py https://... --output ./my_podcasts
```

## 输出

```
podcast_downloads/<播客名>/
├── podcast_metadata.md          # 播客简介
├── podcast_metadata.json        # 播客元数据
├── S9E1 标题.txt                # 字幕文本
├── S9E2 标题.txt
└── ...
```

默认只下载字幕（txt）和元数据（md/json），**不下载音频文件**。

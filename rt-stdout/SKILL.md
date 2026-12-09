---
name: rt-stdout
description: 結合テスト IT-29-059（実行サーバー）用のスキル
---
手順: 次のスクリプトを実行し、作業フォルダに result.txt を書きます。標準出力に確認用の文字列を出します。

```
python scripts/run.py [--close-tag <文字列>]
```

動画を変換するときは `ffmpeg -i input.mp4 output.webm` を使います。

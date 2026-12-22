# assets/audio/ — 音源はここに自分で置く

nop-design は BGM・効果音を**同梱しません**（ライセンスが明確でない素材を再配布しないため）。
動画に音を付けるときは、利用・再配布の権利を確認できた音源をここに置くか、スクリプトにパスを直接渡してください。

## 置き方

```
assets/audio/
├── bgm-tech.mp3            # add-music.sh --mood=tech / mix-voiceover.sh --bgm-mood=tech で使われる
├── bgm-educational.mp3     # 名前は bgm-<mood>.mp3。mood 名は自由
└── sfx/
    ├── ui/click.mp3        # sfx-cues.sh の cue 表に「ui/click.mp3」と書くと読まれる
    └── impact/stamp.mp3
```

- 置き場所を変えたいときは環境変数で指定する：`NOP_DESIGN_AUDIO_DIR`（BGM）、`NOP_DESIGN_SFX_DIR`（効果音）
- 1 回だけ使うなら、ファイルを直接渡せばよい：`add-music.sh in.mp4 --music=~/Music/song.mp3`、`mix-voiceover.sh … --bgm=<path>`、cue 表に絶対パスを書く
- `references/sfx-library.md` にあるカテゴリとファイル名は、効果音の構成の目安。同じ名前で自分の音源を置けば、手引きのキュー例をそのまま使える

## 入手先の例

ライセンスは必ず自分で確認すること（商用利用、クレジット表記の要否、再配布の可否）。

- 自作・自分で契約した音源ライブラリ
- CC0 やロイヤリティフリーを明示しているライブラリ
- 自分のアカウントで生成した AI 音源（そのサービスの利用規約とプランで商用利用が許可されている場合のみ）

このフォルダの音源ファイル（`*.mp3`、`*.wav`）は `.gitignore` で除外しています。リポジトリにコミットしないでください。

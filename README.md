# RDUF データ共有・公開制度検討部会 ウェブサイト

研究データ利活用協議会（RDUF）データ共有・公開制度検討部会の活動紹介と、「研究データの公開・利用条件指定ガイドライン」の利用事例を掲載する GitHub Pages サイトです。

## ページ構成

| ページ | ファイル | 内容 |
| --- | --- | --- |
| 部会について（トップ） | `index.md` | 部会の概要と主な活動 |
| ガイドライン | `guideline.md` | ガイドラインの概要、5つの質問、本文・関連資料、引用方法 |
| 利用事例 | `cases.html` ＋ `_data/cases.yml` | ガイドラインの利用・被言及事例（区分別） |
| 成果・発表 | `outputs.md` | メンバーの論文・発表、RDUF での報告資料 |

## 利用事例の追加・修正

`_data/cases.yml` を編集するだけでページに反映されます。該当する区分の `items` に次の形式で追記してください。

```yaml
    - org: 機関名
      title: 文書名・ページ名
      date: 2025年4月          # 不明なら省略
      where: ガイドラインを参照している箇所や使われ方
      url: https://example.org/...
      note: 補足（任意）
      added: "2026-11"        # 追加した年月
      weak: true              # 参考文献での言及のみの場合（任意）
```

区分を増やすときは `id`（ページ内リンク用の英字）、`name`、`items` を持つブロックを追加します。最終確認日は `_config.yml` の `cases_checked` を更新してください。

## 公開手順

1. GitHub の `rduf-license` 組織に、リポジトリ `rduf-license.github.io` を作成します（Public）。
2. このフォルダの内容を push します。

   ```sh
   git remote add origin https://github.com/rduf-license/rduf-license.github.io.git
   git push -u origin main
   ```

3. リポジトリの **Settings → Pages** で、Source を「Deploy from a branch」、Branch を `main` / `/ (root)` にします。
4. 数分後に https://rduf-license.github.io/ で公開されます。

別名のリポジトリ（例: `rduf-license/website`）で公開する場合は、`_config.yml` の `baseurl` を `"/website"` に、`repository` を `rduf-license/website` に変更してください。URL は `https://rduf-license.github.io/website/` になります。

## ローカルでの確認

GitHub Pages が Jekyll でビルドするため、ローカルで確認する場合は Jekyll を使います。

```sh
gem install jekyll
jekyll serve
```

Ruby 環境がない場合は、簡易プレビュー（Python）も使えます。

```sh
pip install "python-liquid>=3" markdown pyyaml
python tools/preview.py   # _preview/ に HTML を出力
```

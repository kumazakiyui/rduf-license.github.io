# RDUF データ共有・公開制度検討部会 ウェブサイト

研究データ利活用協議会（RDUF）データ共有・公開制度検討部会の活動紹介と、「研究データの公開・利用条件指定ガイドライン」の利用事例を掲載する GitHub Pages サイトです。

## ページ構成

| ページ | ファイル | 内容 |
| --- | --- | --- |
| 部会について（トップ） | `index.md` | 部会の概要と主な活動 |
| ガイドライン | `guideline.md` | ガイドラインの概要、5つの質問、本文・関連資料、引用方法 |
| 利用事例 | `cases.html` ＋ `_data/cases.yml` | ガイドラインの利用・被言及事例（区分別） |
| FAQ | `faq.html` ＋ `_data/faq.yml` | 研究データの共有・公開に関するFAQ（回答のない質問は「回答準備中」に表示） |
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

## FAQ の追加・修正

`_data/faq.yml` を編集します。`answer` が空（`""`）の質問は「回答準備中」に並び、回答を書き込むと Q&A として表示されます。

```yaml
- num: 7
  question: "質問文"
  answer: |
    回答本文（行頭を 4 文字下げる）
```

## 公開について

このリポジトリは GitHub Pages で https://rduf-license.github.io/ として公開されています（`main` ブランチ / `/ (root)`）。`main` にコミットすると数分でサイトに反映されます。GitHub の画面上でファイルを編集してコミットするだけで更新できます。

別名のリポジトリ（例: `rduf-license/website`）に移す場合は、`_config.yml` の `baseurl` を `"/website"` に、`repository` を `rduf-license/website` に変更してください。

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

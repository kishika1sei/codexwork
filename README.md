# Markdown & Diagram Studio (Django)

## 概要
メモや要件から Markdown 文書と Mermaid 図を作成できる Web アプリです。  
出力はそのままコピーでき、図は PNG/SVG として保存できます。

## 背景
このプロジェクトは **Codex の使い方を試す** ことを目的に制作しました。  
制作時間は **2時間弱** です。

## 準備するもの
- Python 3.12
- インターネット接続（OpenAI API と CDN 読み込み用）
- OpenAI API キー

## 環境構築

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## 環境変数

`.env.example` をコピーして `.env` を作成し、API キーを設定します。

```bash
cp .env.example .env
```

## 起動

```bash
.venv/bin/python src/manage.py migrate
.venv/bin/python src/manage.py runserver
```

ブラウザで `http://127.0.0.1:8000/` を開いて確認します。

## 使い方
- 「Markdownを作る」: 入力内容を Markdown に整形します。
- 「図（Mermaid）を作る」: Mermaid 記法で図を生成します。
- 出力は Markdown 出力欄からコピーできます。
- Mermaid は PNG/SVG として保存できます。

## テスト

```bash
PYTHONPATH=src .venv/bin/python -m pytest
```

## プロジェクト構成
- `src/` Django 本体
- `src/editor/` UI とテンプレート
- `src/llm/` LLM 連携のサービス層
- `tests/` pytest テスト

## 開発の補足
- 依存は `requirements.txt` で管理します。
- 画面は `src/editor/templates/editor/index.html` にあります。
- LLM のプロンプトは `src/llm/prompts.py` に定義しています。
- Markdown プレビューと Mermaid は CDN（`marked` / `mermaid`）を利用します。

## 運用ルール
- 承認待ちを挟まず、アプリが完成するまで連続して作業します。
- 追加の確認が必要な場合でも、基本は作業を止めずに進めます。

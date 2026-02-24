# ポモドーロタイマーWebアプリ アーキテクチャ案

## 1. ディレクトリ構成

```
1.pomodoro/
  app.py           # Flaskアプリ本体
  timer.py         # タイマー処理ロジック
  settings.py      # 設定管理ロジック
  tests/           # ユニットテスト用ディレクトリ
    test_timer.py  # タイマー機能のテスト
    test_app.py    # Flask APIのテスト
  templates/
    index.html     # メインUI
  static/
    css/
      style.css    # デザイン用CSS
    js/
      timer.js     # タイマー制御用JS
```

## 2. フロントエンド
- HTML: UIモックに基づき、タイマー表示・操作ボタン・設定項目を配置
- CSS: UIモックのデザインを再現
- JavaScript: タイマーのカウントダウン、開始・停止・リセット、通知などの動作を関数化して実装

## 3. バックエンド（Flask）
- タイマーや設定管理のロジックをapp.pyから分離し、timer.pyやsettings.pyで実装
- BlueprintでAPIやビューを分割
- 設定値や履歴の保存・取得はDBやセッションを利用
- APIエンドポイントはAjaxで呼び出し

## 4. テスト
- Python側はpytest等でユニットテストを実施
- Flaskのテストクライアントやモックを活用
- JavaScript側はJestやMocha等でロジック部分をテスト

## 5. 拡張性
- ユーザー認証（必要ならFlask-Login等）
- 履歴管理（DB導入：SQLiteなど）
- 通知機能（ブラウザ通知API）

## 6. ユニットテストのしやすさへの配慮
- ビジネスロジックをPythonクラスや関数として分離
- テスト用ディレクトリを設置
- モック・スタブを活用し外部依存を排除
- JavaScriptも関数化してテスト可能な構造に

---

このアーキテクチャにより、UIモックの再現と機能拡張が容易であり、ユニットテストの実施・保守性向上にも配慮しています。

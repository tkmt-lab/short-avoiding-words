# packet — Linux 検査（新しい写し）

- 対象：当時の配布一式（現行版の検査ではない）（packet version 1.0.0, manuscript v1.1）
- MANIFEST.json の sha256：`9be9a7298f8e58c0aa092d5db419eeed79548d971b967ae701d4021b6b043891`
- 環境：Linux x86_64（`Linux vm 6.18.44-fc-v233 #1 SMP PREEMPT_DYNAMIC x86_64 GNU/Linux`、glibc 2.39）、Python 3.13.18（ほかに 3.11.18 と 3.12.3 でも実行）
- 一式の中身は書き換えていない（取り寄せた直後に別の場所へ写しを取り、すべての実行のあとに `diff -r` で差がないことを確かめた）

## 判定：PASS

## 1. 指定されたコマンド

| コマンド | 終了コード | 時間 | 結果 |
|---|---:|---:|---|
| `python3 --version` | 0 | 0.013 s | Python 3.13.18 |
| `uname -a` | 0 | 0.004 s | Linux vm 6.18.44-fc-v233 … x86_64 GNU/Linux |
| `python3 -B verify.py` | 0 | 1.949 s（受領記録の wall_seconds は 1.844） | `"status": "PASS"` |
| `find . -newer verify.py -type f` | 0 | 0.007 s | 出力なし（新しいファイルはない） |
| `find . -newer verify.py`（ディレクトリも含む） | 0 | 0.004 s | 出力なし |
| `find . -name __pycache__` | 0 | 0.004 s | 出力なし |
| `diff -r <取り寄せ直後の写し> .` | 0 | 0.008 s | 差なし |
| 自前の MANIFEST 照合（下記） | 0 | 0.034 s | 131/131 一致 |

`verify.py` の受領記録の要点：manifest_files 131、frozen_sources 99、predicates 46、section_locator_sets 7、table_rows 18、saved_maps 1,520,830,080、saved_core_totals {14: 329,883,840, 15: 4,516,752,240}、saved_numeric_cores 962,357,760、saved_maximum_words_replayed 7、small_replay maps 24,600（m=6: 120 / 最大 9、m=7: 1800 / 最大 10、m=8: 22680 / 最大 12。O1/O2 の内訳は VERIFY.md の表と一致）、negative_controls 3 件、heavy_enumerations_rerun false、network_used false。

### 各コマンドの出力の最後 20 行

```
== python_version
Python 3.13.18
== uname
Linux vm 6.18.44-fc-v233 #1 SMP PREEMPT_DYNAMIC @0 x86_64 x86_64 x86_64 GNU/Linux
== verify
          "6": 5615,
          "7": 6589,
          "8": 5336,
          "9": 2025
        },
        "m": 8,
        "maps_mod_rotation": 22680,
        "max_avoid_length": 12
      }
    ],
    "scope": "m=6..8 only; every E permutation; no synchronization filter; no late-O2-branch coverage claim"
  },
  "sources": {
    "frozen_sources": 99,
    "predicates": 46,
    "section_locator_sets": 7
  },
  "status": "PASS",
  "wall_seconds": 1.8442660100000126
}
== find_newer
== find_newer_all
== pycache
== diff_pristine
== manifest_check
listed 131 actual 131 ok 131 bad 0
unlisted []
missing []
manifest keys ['algorithm', 'files']
```

## 2. MANIFEST の自前照合

検査用のスクリプトは一式の外に置き、`os.walk` で全ファイルを列挙して `hashlib.sha256` と大きさを計算した（`python3 -I -B` で実行）。

- 目録の件数：131。実際のファイル数（MANIFEST.json を除く）：131
- sha256 と大きさが一致：131。食い違い：0
- 目録に無いファイル：なし
- 目録にあって欠けているファイル：なし
- MANIFEST.json の鍵は `algorithm`（sha256）と `files` だけ

## 3. 追加で確かめたこと

- Python 3.11.18 → PASS（2.354 s）、3.12.3 → PASS（2.077 s）、3.13.18 → PASS。README の「3.11 以降」の下限で通る
- 別の作業ディレクトリ（`cd /`）から絶対パスで実行 → PASS
- `-B` を付けない `python3 verify.py` → PASS。`__pycache__` もできない（`sys.dont_write_bytecode` が import の前に設定されているため）
- `--output` で一式の外に受領記録を書く → rc 0。一式の中の `./x.json` を指定 → rc 1 `FAIL: Receipt must be new and outside the sealed packet`（記述どおり）
- `--manifest-only` → PASS（0.04 s）
- 拒否の確認（使い捨ての写しで実施。本体には触れていない）：
  - 余分なファイル `extra.txt` → rc 1 `Unlisted or missing packet files`
  - README.md を書き換え → rc 1 `Manifest mismatch: README.md`
  - LICENSE を削除 → rc 1 `Missing file or symlink: LICENSE`
  - `__pycache__/` を作成 → rc 1 `Unexpected bytecode directory`
  - シンボリックリンク → rc 1 `Unexpected symlink: link.md`
  - `.DS_Store` → rc 1 `Unlisted or missing packet files`
- CI の 2 段目の再現：写しを `git init` して commit（132 ファイル）→ `PYTHONDONTWRITEBYTECODE=1 python3 -B verify.py` で PASS → workflow の `__pycache__` なし・`git status --porcelain` 空の確認も通った（rc 0）
- 改行コード：verify.py、README.md、VERIFY.md に CR はない。大文字小文字だけが違うパスの重なりもない

## 4. 2026-11-05 当時の気づき（現行版の状態ではない）

- **Linux だけで起きる問題は見つからなかった。** 3.11、3.12、3.13 のどれでも PASS。書き込みも bytecode も出ない
- README と VERIFY.md の数値（99 snapshots、46 predicates、7 locator sets、7 witnesses、24,600 maps、m=6/7/8 の表、18 行の表）は実行結果と一致した。60 秒の時間予算に対して約 2 秒
- **VERIFICATION-RECORD.md 39 行目** に「Linux execution remains unperformed while the environment decision is pending」とある。今回の検査で Linux の実行は済んだので、公開前にこの記述を直すなら、改めて MANIFEST を作り直して封をする必要がある（「hosted CI has not run」の部分は今回も変わらない）
- verify.py の許可は 644（実行ビットなし）。shebang はあるが `./verify.py` では動かない。README・VERIFY.md・CI は `python3 -B verify.py` と書いているので、記述とのずれはない

# ショート動画（Kurage 考察ショート）の作り方

ブログ記事やデモの中身を、30〜60秒の縦型ショートにする。見出しは「…｜…」。

**題名・画面・記事の説明・告知に「驚き」という言葉を入れない**（2026-12-27 ユーザー指示「作り方としてはいいんだけど、驚きって動画にしなくてもいい」）。題名は中身をそのまま言う「…｜…」。

前例: 除雪ロボット AF GENESIS（`specs/2026-12-10-aeroforge.json`・Kurage ジョブ 39e4443f5b38bcf5）、
取扱メーカーの実績（2026-11-30 の18本）、『AIシステム基盤の作り方』の章の紹介（2026-12-12）、Kurage Mind-Store（`specs/build_20261214_kmind.py`）。

**いつ作るか：ブログ（vibeblog・X-Direct ブログ exdirect.net/guide/）を書いたら、頼まれなくても必ず作る**（2026-12-15 ユーザー指示）。前例: Kurage JPYC Pay（`specs/build_20261215_jpyc.py`）。

PV（`/kpv/<id>`・kpvgen・kplaybook の pv-make）とは別のものです。考察ショートは Kurage の動画（`kuragev.php?id=<id>`）として登録し、記事に埋め込む。

## 手順

1. **元の記事を先に公開しておく**（`blog_url` に入れる URL が 200 であること）。数字・事実は、記事か公式の資料で確かめたものだけ書く。価格は書かない
2. **H3 の背景を1本だけ作る**（縦 768×1344・8秒・文字なし）
   - プロンプトを `<製品>-sales/kosatsu/h3_<tag>_prompt.txt` に書く（英語・Cinematic・主張を1つの光景に・`no text, no letters, no captions`・`8 seconds`）
   - `cd /home/kojima/work/kpvgen && /usr/bin/python3 enqueue_h3.py --prompt "$(cat …prompt.txt)" --out h3-kosatsu-<tag>-8s.mp4 --width 768 --height 1344`
   - rq キュー `h3-192-168-0-14`（1本約19分。前のジョブがあれば順番待ち）。ジョブ番号を `h3_enqueue.log` に控える
3. **場面の画像を用意する**（`kurage/kosatsu/assets/<slug>/`）
   - ブログやデモの画面を横長で撮る（1280 幅で撮って要るところを切る。幅 980・帯の高さに縮めて黄色い枠のカードになる）。価格が写る欄は外す
   - 強調したいところは `bg_marks: [[x, y, w, h]]`（元画像の座標）で黄色いマーカー
4. **spec を build スクリプトで書く**（`specs/build_YYYYMMDD_<tag>.py` → `specs/<slug>.json`）
   - `title`「…｜…」（「驚き」は入れない）・`blog_url`・`summary`・`keywords`
   - `bgm: kpvgen/outputs/acestep_queue/kosatsu-tension-bgm-01.mp3`・`bgm_volume: 0.17`
   - 場面は5〜6個。1場面目と最後は H3（最後は `bg_start: 4` で別のところを使う）、間は画像
   - 各場面に `kicker`（小見出し）・`headline`（大見出し・12字前後）・`narration`（字幕）・`reading`（読み上げ。数字・英字・読み違えやすい語はかなに）・`telops`（2〜3個・強調する語を【】で囲む）
   - 最後の場面は「続きは、エクスブリッジのブログで。」で締める
   - 作り直すときも `kurage_job_id` は引き継ぐ（build スクリプトが old から写す）
5. **H3 ができたら作って登録する**: `specs/render_YYYYMMDD_<tag>.sh`（H3 の mp4 ができるまで待って `kosatsu_short.py <spec> --register`）を背景で動かす
   - 終わると「Kurage に登録 <id> https://kurage.exbridge.jp/kuragev.php?id=<id>」が出る
6. **出来上がりを見る**: `kurage/outputs/kosatsu/<slug>/short.mp4` からコマを抜き、見出し・テロップが切れていないか、字幕と読みが合っているかを見る。`kuragev.php?id=<id>` が 200
7. **記事に入れる**: サムネ `https://kurage.exbridge.jp/thumbs/<id>.jpg` を画像にして、`kuragev.php?id=<id>#ref=vibeblog-<記事>` へリンク。vibeblog は `publish.py blog/<slug>.md --no-sns` で出し直す
8. **知らせる**: AIxSNS（`author=kurage` は動画告知）・IndexNow（kindex_push）

## 止まるところ

- H3 を2本以上作りたくなったとき（作るのは1本）
- YouTube に上げるかどうか（頼まれたときだけ・連投しない）

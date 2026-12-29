"""Core pipeline: tweet URL → script → images → video."""
from __future__ import annotations
import json
import os
import re
import threading
import time
import traceback
import uuid
from pathlib import Path
import urllib.request

from config import JOBS_DIR, KURAGE_ADMIN_USER
from tweet_fetch import fetch_tweet
from script_gen import generate_script, generate_news_script, generate_blog_script, generate_entertainment_short_script
from image_gen import (
    generate_scene_images,
    generate_image,
    generate_or_reuse_image,
    image_generation_metadata,
    normalize_image_provider,
)
from video_gen import generate_video, generate_thumbnail
from video_styles import apply_video_style, resolve_video_style
from static_media import publish_static_media
from title_words import clean_job_titles, clean_title
import wan_gen

WAN_OPENING_SCENES = int(os.environ.get("KURAGE_WAN_OPENING_SCENES", "2"))
WAN_OPENING_ENABLED = os.environ.get("KURAGE_WAN_OPENING_ENABLED", "0").lower() not in {"0", "false", "no", "off"}
JOB_FILE_LOCK = threading.RLock()


def promotional_outros_enabled_for_owner(owner: object) -> bool:
    """Keep promos for admin/legacy jobs, but never add them to general-user videos."""
    normalized = str(owner or "").strip().lstrip("@").lower()
    return not normalized or normalized == KURAGE_ADMIN_USER


def job_path(job_id: str) -> Path:
    return JOBS_DIR / f"{job_id}.json"


def atomic_write_job_file(path: Path, data: dict) -> None:
    """Atomically replace job JSON with a per-write temporary file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    clean_job_titles(data)   # 題名に「驚き」「驚愕」などを出さない（title_words.py）
    temporary = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def load_job(job_id: str) -> dict | None:
    p = job_path(job_id)
    with JOB_FILE_LOCK:
        if not p.exists():
            return None
        return json.loads(p.read_text(encoding="utf-8"))


def update_job(job_id: str, **kwargs):
    JOBS_DIR.mkdir(parents=True, exist_ok=True)
    p = job_path(job_id)
    with JOB_FILE_LOCK:
        data = {}
        if p.exists():
            data = json.loads(p.read_text(encoding="utf-8"))
        data.update(kwargs)
        data["updated_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        atomic_write_job_file(p, data)
        return data


def replace_job(job_id: str, data: dict) -> dict:
    with JOB_FILE_LOCK:
        atomic_write_job_file(job_path(job_id), data)
        return data


def increment_job_views(job_id: str) -> dict | None:
    """Increment view metadata under the same lock as all pipeline writes."""
    p = job_path(job_id)
    with JOB_FILE_LOCK:
        if not p.exists():
            return None
        job = json.loads(p.read_text(encoding="utf-8"))
        try:
            views = max(0, int(job.get("views") or 0))
        except (TypeError, ValueError):
            views = 0
        job["views"] = views + 1
        job["viewed_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        atomic_write_job_file(p, job)
        return job


def sanitize_image_prompt(prompt: str) -> str:
    """Keep generated images text-free; readable text is rendered in HyperFrames."""
    value = " ".join(str(prompt or "").replace("\n", " ").split())
    replacements = [
        (r"large readable Japanese headline cards?", "blank headline panels without text"),
        (r"readable Japanese headline cards?", "blank headline panels without text"),
        (r"Japanese headline cards?", "blank headline panels"),
        (r"large readable text", "blank text-free panel"),
        (r"readable text", "blank text-free panel"),
        (r"floating numbers", "floating abstract UI blocks"),
        (r"Card showing\s*'[^']*'", "blank UI card"),
        (r'Card showing\s*"[^"]*"', "blank UI card"),
        (r"card showing\s*'[^']*'", "blank UI card"),
        (r'card showing\s*"[^"]*"', "blank UI card"),
    ]
    for pattern, replacement in replacements:
        value = re.sub(pattern, replacement, value, flags=re.IGNORECASE)
    value = re.sub(r"'[^']{2,80}'", "", value)
    value = re.sub(r'"[^"]{2,80}"', "", value)
    if "no text" not in value.lower():
        value += ", no text, no letters, no numbers, blank cards only"
    return value[:260].strip(" ,")


def apply_opening_overlays(script: dict) -> dict:
    """Add HyperFrames-rendered opening copy so ERNIE/Wan never has to draw text."""
    scenes = script.get("scenes") if isinstance(script, dict) else []
    if not isinstance(scenes, list) or not scenes:
        return script
    title = str(script.get("title") or "ニュース反応まとめ").strip()
    first = scenes[0]
    first.setdefault("overlay_headline", title[:28])
    first.setdefault("overlay_subtitle", str(first.get("narration") or "")[:64])
    first.setdefault("overlay_badge", "NEWS REACTION")
    if len(scenes) > 1:
        second = scenes[1]
        second.setdefault("overlay_headline", "みんなの意見")
        second.setdefault("overlay_subtitle", str(second.get("narration") or "")[:64])
        second.setdefault("overlay_badge", "COMMENTARY")
    return script


def generate_wan_opening_assets(job_id: str, script: dict, assets_dir: Path, count: int = WAN_OPENING_SCENES) -> list[Path]:
    """Generate only the opening scenes with Wan and save them as scene_XX.mp4."""
    if not WAN_OPENING_ENABLED or count <= 0:
        return []
    scenes = script.get("scenes") or []
    opening = []
    for scene in scenes[:count]:
        prompt = sanitize_image_prompt(scene.get("image_prompt") or "")
        opening.append({
            "index": scene.get("index", len(opening)),
            "label": str(scene.get("index", len(opening))),
            "image_prompt": (
                "simple stickman explainer animation, expressive stick figure, "
                "bright white studio, blank UI cards only, no text, no letters, "
                "vertical 9:16, gentle camera motion, " + prompt
            )[:360],
        })
    if not opening:
        return []
    try:
        update_job(job_id, status="wan_opening", progress=55)
        urls = wan_gen.generate_wan_videos(opening)
        saved: list[Path] = []
        for i, url in enumerate(urls[:len(opening)]):
            if url.startswith("/"):
                url = wan_gen.WAN_API + url
            out = assets_dir / f"scene_{i:02d}.mp4"
            print(f"  [wan opening] scene {i}: {url}", flush=True)
            urllib.request.urlretrieve(url, str(out))
            if out.exists() and out.stat().st_size > 0:
                saved.append(out)
        if saved:
            update_job(job_id, wan_opening_count=len(saved), wan_opening_files=[str(p) for p in saved])
        return saved
    except Exception as exc:
        print(f"[{job_id}] wan opening skipped: {exc}", flush=True)
        update_job(job_id, wan_opening_error=str(exc))
        return []


def mark_job_done(job_id: str, video_path: Path, thumb_path: Path):
    """Mark a job complete and best-effort publish SEO-friendly static media."""
    update_job(job_id, status="done", progress=100, video_file=str(video_path),
               thumbnail_file=str(thumb_path) if thumb_path.exists() else "",
               error=None, traceback=None, static_media_error=None)
    try:
        # A completed job may be a rerender with the same public URL. Force the
        # upload so URL metadata cannot make a newly rendered MP4 look synced.
        result = publish_static_media(job_id, force=True)
        if result.get("ok"):
            update_job(job_id, static_media_status="synced")
        else:
            update_job(job_id, static_media_status="error", static_media_error=str(result.get("error") or result))
            print(f"[{job_id}] static media sync skipped/failed: {result}", flush=True)
    except Exception as exc:
        update_job(job_id, static_media_status="error", static_media_error=str(exc))
        print(f"[{job_id}] static media sync failed: {exc}", flush=True)


def run_render_existing_assets(job_id: str) -> None:
    """Rebuild narration/video from the stored script and complete image set."""
    job_dir = JOBS_DIR / job_id
    try:
        job = load_job(job_id)
        if not job:
            raise RuntimeError("job metadata is unavailable")
        script = job.get("script") or {}
        scenes = script.get("scenes") if isinstance(script, dict) else None
        if not isinstance(scenes, list) or not scenes:
            raise RuntimeError("stored script.scenes is unavailable")
        assets_dir = job_dir / "assets"
        image_paths: list[Path] = []
        for position, scene in enumerate(scenes):
            index = int(scene.get("index", position))
            path = assets_dir / f"scene_{index:02d}.png"
            if not path.is_file() or path.stat().st_size < 1024:
                raise RuntimeError(f"stored image is unavailable: {path.name}")
            image_paths.append(path)
        from telop_gen import WHITE_STUDIO_CM_PRESET, generate_edl

        editor_mode = str(job.get("editor_mode") or "normal").strip().lower()
        edl = generate_edl(script, editor_mode, job_dir)
        visual_preset = WHITE_STUDIO_CM_PRESET if str(job.get("source") or "").startswith("kmontage") else ""
        if visual_preset:
            edl["visual_preset"] = visual_preset
        include_promotional_outros = promotional_outros_enabled_for_owner(job.get("owner"))
        update_job(
            job_id,
            status="rendering",
            progress=75,
            error=None,
            traceback=None,
            image_count=len(image_paths),
            telop_editor=edl.get("editor"),
            telop_visual_preset=visual_preset or None,
            promotional_outros_enabled=include_promotional_outros,
        )
        video_path = generate_video(
            script,
            image_paths,
            job_dir,
            vtuber_mode=bool(job.get("vtuber_mode")),
            edl=edl,
            include_promotional_outros=include_promotional_outros,
        )
        mark_job_done(job_id, video_path, job_dir / "thumbnail.jpg")
        print(f"[{job_id}] existing-assets rerender done: {video_path}", flush=True)
    except Exception as exc:
        tb = traceback.format_exc()
        print(f"[{job_id}] existing-assets rerender ERROR: {exc}\n{tb}", flush=True)
        update_job(job_id, status="error", error=str(exc), traceback=tb)


def script_summary_text(script: dict, limit: int = 220) -> str:
    """Build a Japanese description from generated narration scenes."""
    scenes = script.get("scenes") if isinstance(script, dict) else []
    lines: list[str] = []
    if isinstance(scenes, list):
        for scene in scenes:
            if not isinstance(scene, dict):
                continue
            narration = str(scene.get("narration") or "").strip()
            if narration:
                lines.append(narration)
    text = " ".join(lines)
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + "…"


def _default_kmontage_thumbnail_spec(script: dict) -> dict:
    """Provide a safe content-derived brief for older kmontage clients."""
    title = str(script.get("title") or "Kurage Montage").strip()[:34]
    scenes = script.get("scenes") if isinstance(script.get("scenes"), list) else []
    first = scenes[0] if scenes and isinstance(scenes[0], dict) else {}
    first_prompt = str(first.get("image_prompt") or "")
    return {
        "enabled": True,
        "headline": title,
        "topic_label": "KURAGE  ×  INSIGHT",
        "image_prompt": (
            "Premium vertical 9:16 editorial video poster art for Kurage Montage. "
            f"Topic: {title}. Visual basis: {first_prompt[:220]}. "
            "Show the canonical Kurage AI character as a confident technology navigator, "
            "waist-up in the lower-right, with large uncluttered headline space in the upper-left. "
            "Bright White Studio, off-white and pale aqua, subtle cyan technical details, one coral "
            "accent, commercial Japanese technology magazine quality. No readable text, letters, "
            "numbers, logos, watermark, black background, or extra people."
        ),
    }


def generate_kmontage_thumbnail_assets(
    job_id: str,
    request: dict,
    script: dict,
    assets_dir: Path,
    image_provider: str,
) -> dict:
    """Generate one dedicated poster art layer; fail open to scene 0."""
    source = str(request.get("source") or "")
    if not source.startswith("kmontage"):
        return {"status": "skipped"}
    spec = request.get("thumbnail") if isinstance(request.get("thumbnail"), dict) else {}
    if not spec:
        spec = _default_kmontage_thumbnail_spec(script)
    if spec.get("enabled") is False:
        return {"status": "disabled", "spec": spec}

    headline = str(spec.get("headline") or script.get("title") or "Kurage Montage").strip()[:40]
    topic = str(spec.get("topic_label") or "KURAGE  ×  INSIGHT").strip()[:42]
    prompt = sanitize_image_prompt(str(spec.get("image_prompt") or ""))
    if not prompt:
        prompt = _default_kmontage_thumbnail_spec(script)["image_prompt"]
    output = assets_dir / "thumbnail_base_generated.png"
    try:
        print(f"  [thumbnail] generating dedicated poster: {prompt[:80]}...", flush=True)
        path = generate_or_reuse_image(
            prompt,
            output,
            width=1080,
            height=1920,
            provider=image_provider,
        )
        (assets_dir / "thumbnail_title.txt").write_text(headline + "\n", encoding="utf-8")
        (assets_dir / "thumbnail_topic.txt").write_text(topic + "\n", encoding="utf-8")
        (assets_dir / "thumbnail_spec.json").write_text(
            json.dumps({**spec, "headline": headline, "topic_label": topic, "image_prompt": prompt},
                       ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        metadata = image_generation_metadata(path)
        result = {
            "status": "generated",
            "file": str(path),
            "requested_provider": image_provider,
            "actual_provider": str(metadata.get("actual_provider") or image_provider),
            "fallback": bool(metadata.get("fallback")),
            "headline": headline,
            "topic_label": topic,
        }
        update_job(job_id, thumbnail_generation=result, thumbnail_spec=spec)
        return result
    except Exception as exc:
        result = {
            "status": "fallback_scene_0",
            "error": str(exc),
            "headline": headline,
            "topic_label": topic,
        }
        update_job(job_id, thumbnail_generation=result, thumbnail_spec=spec)
        print(f"  [thumbnail] dedicated poster failed; using scene 0: {exc}", flush=True)
        return result


def normalize_provided_script(script: dict, video_style: str = "auto", scene_duration: int = 10) -> dict:
    """Validate a caller-provided script without asking the LLM to rewrite it.

    This is used by tools such as kmontage where the upstream analysis already
    produced a faithful reference-video script. Kurage should render it, not
    dilute it through the generic news-script generator.
    """
    if not isinstance(script, dict):
        raise ValueError("script must be a JSON object")
    scenes = script.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        raise ValueError("script.scenes is required")
    out = {
        "title": clean_title(str(script.get("title") or "Kurage動画").strip()[:80]),
        "scenes": [],
    }

    def _split_long_narration(text: str, max_chars: int = 75, min_chars: int = 18) -> list[str]:
        """Keep externally supplied scripts watchable by avoiding one giant scene."""
        text = str(text or "").strip()
        if len(text) <= max_chars:
            return [text] if text else []

        # Prefer semantic breaks first, then fall back to fixed-size chunks.
        parts = [
            " ".join(p.split())
            for p in re.split(r"(?<=[。！？!?])\s*|[\n\r]+", text)
            if p.strip()
        ]
        if len(parts) <= 1:
            parts = [p.strip() for p in re.split(r"\s+", text) if p.strip()]

        chunks: list[str] = []
        current = ""
        for part in parts:
            if not current:
                current = part
            elif len(current) + len(part) + 1 <= max_chars:
                current = f"{current} {part}"
            else:
                chunks.append(current)
                current = part

            while len(current) > max_chars:
                chunks.append(current[:max_chars].rstrip())
                current = current[max_chars:].lstrip()
        if current:
            chunks.append(current)

        # Do not leave tiny fragments like "です。" as standalone scenes. They
        # produce broken lip-sync/TTS timing and are worse than a slightly
        # longer neighboring scene.
        merged: list[str] = []
        for chunk in chunks:
            chunk = chunk.strip()
            if not chunk:
                continue
            if len(chunk) < min_chars and merged and len(merged[-1]) + len(chunk) + 1 <= max_chars + min_chars:
                merged[-1] = f"{merged[-1]} {chunk}"
            else:
                merged.append(chunk)
        if len(merged) >= 2 and len(merged[-1]) < min_chars:
            tail = merged.pop()
            merged[-1] = f"{merged[-1]} {tail}"
        return merged

    for i, scene in enumerate(scenes):
        if not isinstance(scene, dict):
            continue
        narration = str(scene.get("narration") or "").strip()
        if not narration:
            continue
        prompt = str(scene.get("image_prompt") or "clean vertical explainer visual, 9:16").strip()
        for chunk in _split_long_narration(narration):
            out["scenes"].append({
                "index": len(out["scenes"]),
                "narration": chunk,
                "image_prompt": prompt,
                "duration": int(scene.get("duration") or scene_duration),
            })
    if not out["scenes"]:
        raise ValueError("script.scenes has no usable narration")

    normalized_scenes: list[dict] = []
    for scene in out["scenes"]:
        narration = str(scene.get("narration") or "").strip()
        if len(narration) < 18 and normalized_scenes:
            prev = normalized_scenes[-1]
            prev["narration"] = f"{prev.get('narration', '')} {narration}".strip()
            prev["duration"] = max(int(prev.get("duration") or scene_duration), int(scene.get("duration") or scene_duration))
        else:
            normalized_scenes.append(scene)
    for idx, scene in enumerate(normalized_scenes):
        scene["index"] = idx
    out["scenes"] = normalized_scenes
    return apply_video_style(out, video_style)


def run_pipeline_from_script(job_id: str, request: dict, vtuber_mode: bool = False, video_style: str = "auto"):
    """Render a caller-provided script directly.

    Unlike run_pipeline_from_news, this path does not call Ollama for script
    generation. It preserves concrete facts and workflow details extracted by
    upstream reference-analysis tools.
    """
    job_dir = JOBS_DIR / job_id
    job_dir.mkdir(parents=True, exist_ok=True)

    try:
        source_url = request.get("source_url") or request.get("url") or ""
        source_title = request.get("source_title") or request.get("title") or "参照動画"
        resolved_style = resolve_video_style(video_style, content_type="reference_script", vtuber_mode=vtuber_mode, title=source_title)
        image_provider = normalize_image_provider(request.get("image_provider"))
        script = normalize_provided_script(request.get("script") or {}, resolved_style)
        if (request.get("source") or "") == "kmontage_news":
            script = apply_opening_overlays(script)
        summary = script_summary_text(script)

        update_job(job_id, status="imaging", progress=35, source=request.get("source") or "kmontage",
                   content_type="reference_video_summary",
                   vtuber_mode=vtuber_mode,
                   video_style=resolved_style,
                   image_provider=image_provider,
                   owner=request.get("owner") or "xb_bittensor",
                   listing_public=bool(request.get("listing_public", True)),
                   image_provider_actual=None,
                   image_provider_fallbacks=0,
                   tweet_url=source_url,
                   original_url=source_url,
                   source_title=source_title,
                   source_platform=request.get("source_platform") or "",
                   tweet_text=summary,
                   tweet_author=request.get("source_name") or "Kurage Montage",
                   tweet_author_name=source_title,
                   script=script,
                   title=script.get("title"),
                   display_title=script.get("title"),
                   summary_title=script.get("title"),
                   summary=summary,
                   display_summary=summary)
        print(f"[{job_id}] provided script: {script.get('title')} ({len(script.get('scenes', []))} scenes)", flush=True)

        scenes = script.get("scenes") or []
        # kmontage系(標準/news)の絵の単調さ対策: プロンプトだけにスタイル+構図を
        # 前置する(枚数/解像度/ステップ不変)。対象sourceを限定し他フローは従来通り。
        _src = str(request.get("source") or "kmontage")
        if _src.startswith("kmontage"):
            from visual_styles import apply_visual_variety
            scenes = apply_visual_variety(scenes, _src, job_id, source_title)
        assets_dir = job_dir / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)

        image_paths = []
        actual_image_providers: set[str] = set()
        image_provider_fallbacks = 0
        for scene in scenes:
            idx = scene.get("index", len(image_paths))
            out = assets_dir / f"scene_{idx:02d}.png"
            prompt = scene.get("image_prompt", "clean vertical explainer visual, 9:16")
            prompt = sanitize_image_prompt(prompt)
            scene["image_prompt"] = prompt
            print(f"  [script image] scene {idx}: {prompt[:60]}...", flush=True)
            if idx > 0:
                time.sleep(3)
            path = generate_or_reuse_image(prompt, out, provider=image_provider)
            image_paths.append(path)
            provider_metadata = image_generation_metadata(path)
            actual_provider = str(provider_metadata.get("actual_provider") or image_provider)
            actual_image_providers.add(actual_provider)
            if provider_metadata.get("fallback"):
                image_provider_fallbacks += 1
            provider_actual_label = (
                next(iter(actual_image_providers))
                if len(actual_image_providers) == 1
                else "mixed"
            )
            update_job(
                job_id,
                status="imaging",
                progress=min(69, 35 + round(34 * len(image_paths) / max(1, len(scenes)))),
                image_count=len(image_paths),
                current_scene=idx,
                image_provider_actual=provider_actual_label,
                image_provider_fallbacks=image_provider_fallbacks,
            )
        update_job(job_id, image_count=len(image_paths))

        # kmontage creates one content-specific 9:16 poster art layer in
        # addition to the scene images. Text remains deterministic in Pillow.
        thumbnail_result = generate_kmontage_thumbnail_assets(
            job_id,
            request,
            script,
            assets_dir,
            image_provider,
        )
        if thumbnail_result.get("status") == "generated":
            actual = str(thumbnail_result.get("actual_provider") or image_provider)
            actual_image_providers.add(actual)
            if thumbnail_result.get("fallback"):
                image_provider_fallbacks += 1
            provider_actual_label = next(iter(actual_image_providers)) if len(actual_image_providers) == 1 else "mixed"
            update_job(
                job_id,
                progress=70,
                image_provider_actual=provider_actual_label,
                image_provider_fallbacks=image_provider_fallbacks,
            )

        # WAN opening generation is disabled by default. Use only when explicitly
        # enabled for an isolated experiment; production news videos must stay on
        # the regular HyperFrames/image pipeline.
        if WAN_OPENING_ENABLED and (request.get("source") or "") == "kmontage_news":
            generate_wan_opening_assets(job_id, script, assets_dir)

        # テロップ・システムv2: 編集判断(EDL)を作ってからレンダリング。
        # editor_mode=llm は claude→gemma4→ヒューリスティックの順でfail-open。
        editor_mode = str(request.get("editor_mode") or "normal").strip().lower()
        from telop_gen import WHITE_STUDIO_CM_PRESET, generate_edl
        edl = generate_edl(script, editor_mode, job_dir)
        visual_preset = WHITE_STUDIO_CM_PRESET if _src.startswith("kmontage") else ""
        if visual_preset:
            edl["visual_preset"] = visual_preset
        include_promotional_outros = promotional_outros_enabled_for_owner(request.get("owner"))
        update_job(job_id, editor_mode=editor_mode, telop_editor=edl.get("editor"),
                   telop_visual_preset=visual_preset or None,
                   promotional_outros_enabled=include_promotional_outros)

        update_job(job_id, status="rendering", progress=75)
        video_path = generate_video(
            script,
            image_paths,
            job_dir,
            vtuber_mode=vtuber_mode,
            edl=edl,
            include_promotional_outros=include_promotional_outros,
        )
        thumb_path = job_dir / "thumbnail.jpg"
        mark_job_done(job_id, video_path, thumb_path)
        print(f"[{job_id}] script done: {video_path}", flush=True)

    except Exception as exc:
        tb = traceback.format_exc()
        print(f"[{job_id}] ERROR: {exc}\n{tb}", flush=True)
        update_job(job_id, status="error", error=str(exc), traceback=tb)


def run_pipeline_from_news(job_id: str, news: dict, vtuber_mode: bool = False, video_style: str = "auto"):
    """Run pipeline from multiple news articles (skip tweet fetch)."""
    job_dir = JOBS_DIR / job_id
    job_dir.mkdir(parents=True, exist_ok=True)

    try:
        news_items = news.get("news_items") or []
        first = news_items[0] if news_items else {}
        tweet_text = "、".join(i.get("title", "") for i in news_items[:3])[:120]
        source_title = str(news.get("title") or first.get("title") or tweet_text[:80] or "Horizonニュース").strip()
        resolved_style = resolve_video_style(video_style, content_type="news", vtuber_mode=vtuber_mode, title=source_title)

        update_job(job_id, status="scripting", progress=25, source="horizon",
                   vtuber_mode=vtuber_mode,
                   video_style=resolved_style,
                   tweet_url=first.get("url", ""),
                   tweet_text=tweet_text,
                   tweet_author="Horizon",
                   tweet_author_name=source_title,
                   source_title=source_title,
                   article_title=first.get("title", ""),
                   title=source_title,
                   display_title=source_title)
        print(f"[{job_id}] news: {len(news_items)}件 {tweet_text[:60]}", flush=True)

        NEWS_EXPECTED_SCENES = 12
        script = generate_news_script(news_items, video_style=resolved_style)
        summary = script_summary_text(script)
        script_title = str(script.get("title") or "").strip()
        display_title = source_title or script_title or "Horizonニュース"
        update_job(
            job_id,
            script=script,
            title=display_title,
            display_title=display_title,
            summary_title=script_title or display_title,
            generated_title=script_title,
            tweet_text=summary,
            summary=summary,
            display_summary=summary,
        )
        print(f"[{job_id}] script: {script.get('title')} ({len(script.get('scenes', []))} scenes)", flush=True)

        scenes = script.get("scenes") or []
        assets_dir = job_dir / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)

        update_job(job_id, status="imaging", progress=40)
        image_paths = []
        for scene in scenes:
            idx = scene.get("index", len(image_paths))
            out = assets_dir / f"scene_{idx:02d}.png"
            prompt = scene.get("image_prompt", "cinematic vertical shot, news broadcast style")
            print(f"  [image] scene {idx}: {prompt[:60]}...", flush=True)
            if idx > 0:
                time.sleep(3)
            path = generate_image(prompt, out)
            image_paths.append(path)
        update_job(job_id, image_count=len(image_paths))

        # テロップ・システムv2(通常モード): horizonニュース動画にも適用
        from telop_gen import generate_edl
        edl = generate_edl(script, "normal", job_dir)
        update_job(job_id, telop_editor=edl.get("editor"))

        update_job(job_id, status="rendering", progress=75)
        video_path = generate_video(script, image_paths, job_dir, vtuber_mode=vtuber_mode, edl=edl)
        thumb_path = job_dir / "thumbnail.jpg"
        mark_job_done(job_id, video_path, thumb_path)
        print(f"[{job_id}] done: {video_path}", flush=True)

    except Exception as exc:
        tb = traceback.format_exc()
        print(f"[{job_id}] ERROR: {exc}\n{tb}", flush=True)
        update_job(job_id, status="error", error=str(exc), traceback=tb)


def run_pipeline_from_blog(job_id: str, article: dict, vtuber_mode: bool = False, video_style: str = "auto"):
    """Run 2-minute commentary video pipeline from one blog article."""
    job_dir = JOBS_DIR / job_id
    job_dir.mkdir(parents=True, exist_ok=True)

    try:
        article_title = article.get("title") or "ブログ考察動画"
        article_url = article.get("url") or ""
        article_text = article.get("content") or ""
        resolved_style = resolve_video_style(video_style, content_type="blog", vtuber_mode=vtuber_mode, title=article_title)

        update_job(job_id, status="scripting", progress=25, source="blog",
                   vtuber_mode=vtuber_mode,
                   video_style=resolved_style,
                   tweet_url=article_url,
                   tweet_text=article_text[:240],
                   tweet_author=article.get("source_name") or "Blog",
                   tweet_author_name=article_title)
        print(f"[{job_id}] blog: {article_title[:80]}", flush=True)

        script = generate_blog_script(article, video_style=resolved_style, vtuber_mode=vtuber_mode)
        update_job(job_id, script=script, title=script.get("title") or article_title)
        print(f"[{job_id}] blog script: {script.get('title')} ({len(script.get('scenes', []))} scenes)", flush=True)

        scenes = script.get("scenes") or []
        assets_dir = job_dir / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)

        update_job(job_id, status="imaging", progress=40)
        image_paths = []
        for scene in scenes:
            idx = scene.get("index", len(image_paths))
            out = assets_dir / f"scene_{idx:02d}.png"
            prompt = scene.get("image_prompt", "cinematic vertical 9:16 blog commentary scene")
            print(f"  [blog image] scene {idx}: {prompt[:60]}...", flush=True)
            if idx > 0:
                time.sleep(3)
            path = generate_image(prompt, out)
            image_paths.append(path)
        update_job(job_id, image_count=len(image_paths))

        # テロップ・システムv2(通常モード): ブログ考察動画にも適用
        from telop_gen import generate_edl
        edl = generate_edl(script, "normal", job_dir)
        update_job(job_id, telop_editor=edl.get("editor"))

        update_job(job_id, status="rendering", progress=75)
        video_path = generate_video(script, image_paths, job_dir, vtuber_mode=vtuber_mode, edl=edl)
        thumb_path = job_dir / "thumbnail.jpg"
        mark_job_done(job_id, video_path, thumb_path)
        print(f"[{job_id}] blog done: {video_path}", flush=True)

    except Exception as exc:
        tb = traceback.format_exc()
        print(f"[{job_id}] ERROR: {exc}\n{tb}", flush=True)
        update_job(job_id, status="error", error=str(exc), traceback=tb)


def run_pipeline_from_entertainment_short(job_id: str, article: dict, vtuber_mode: bool = False, video_style: str = "auto"):
    """Run a 30-second safe entertainment-news short video pipeline."""
    job_dir = JOBS_DIR / job_id
    job_dir.mkdir(parents=True, exist_ok=True)

    try:
        article_title = article.get("title") or "芸能ニュース考察"
        article_url = article.get("url") or ""
        article_text = article.get("summary") or article.get("content") or ""
        resolved_style = resolve_video_style(video_style, content_type="entertainment_short", vtuber_mode=vtuber_mode, title=article_title)

        update_job(job_id, status="scripting", progress=25, source="entertainment",
                   content_type="entertainment_short",
                   vtuber_mode=vtuber_mode,
                   video_style=resolved_style,
                   tweet_url=article_url,
                   article_url=article_url,
                   source_url=article.get("source_url") or "",
                   tweet_text=article_text[:240],
                   tweet_author=article.get("source_name") or "Kurage Entertainment",
                   tweet_author_name=article_title)
        print(f"[{job_id}] entertainment short: {article_title[:80]}", flush=True)

        script = generate_entertainment_short_script(article, video_style=resolved_style, vtuber_mode=vtuber_mode)
        update_job(job_id, script=script, title=script.get("title") or article_title)
        print(f"[{job_id}] entertainment script: {script.get('title')} ({len(script.get('scenes', []))} scenes)", flush=True)

        scenes = script.get("scenes") or []
        assets_dir = job_dir / "assets"
        assets_dir.mkdir(parents=True, exist_ok=True)

        # entertainment(1日120本規模)の絵の単調さ対策。スタイルは日替わりにして
        # 同日内のプロンプトキャッシュヒットを維持する(=GPU負荷を増やさない)。
        from visual_styles import apply_visual_variety
        scenes = apply_visual_variety(scenes, "entertainment", job_id, str(script.get("title") or ""))

        update_job(job_id, status="imaging", progress=40)
        image_paths = []
        for scene in scenes:
            idx = scene.get("index", len(image_paths))
            out = assets_dir / f"scene_{idx:02d}.png"
            prompt = scene.get("image_prompt", "abstract entertainment news vertical 9:16")
            print(f"  [entertainment image] scene {idx}: {prompt[:60]}...", flush=True)
            if idx > 0:
                time.sleep(3)
            path = generate_image(prompt, out)
            image_paths.append(path)
        update_job(job_id, image_count=len(image_paths))

        update_job(job_id, status="rendering", progress=75)
        video_path = generate_video(script, image_paths, job_dir, vtuber_mode=vtuber_mode)
        thumb_path = job_dir / "thumbnail.jpg"
        mark_job_done(job_id, video_path, thumb_path)
        print(f"[{job_id}] entertainment done: {video_path}", flush=True)

    except Exception as exc:
        tb = traceback.format_exc()
        print(f"[{job_id}] ERROR: {exc}\n{tb}", flush=True)
        update_job(job_id, status="error", error=str(exc), traceback=tb)


def run_pipeline(job_id: str, tweet_url: str, mode: str = "hyperframes", vtuber_mode: bool = False, video_style: str = "auto"):
    """Run the full pipeline. Resumes from last successful step if data exists."""
    job_dir = JOBS_DIR / job_id
    job_dir.mkdir(parents=True, exist_ok=True)

    try:
        saved = load_job(job_id) or {}
        resolved_style = resolve_video_style(video_style or saved.get("video_style"), content_type="tweet", vtuber_mode=vtuber_mode, title=saved.get("tweet_text", ""))
        update_job(job_id, video_style=resolved_style)

        # Step 1: Fetch tweet（保存済みならスキップ）
        if saved.get("tweet_text"):
            tweet = {
                "text": saved["tweet_text"],
                "author": saved.get("tweet_author", ""),
                "author_name": saved.get("tweet_author_name", saved.get("tweet_author", "")),
            }
            print(f"[{job_id}] tweet: reusing cached data", flush=True)
        else:
            print(f"[{job_id}] fetching tweet: {tweet_url}", flush=True)
            update_job(job_id, status="fetching", progress=10, tweet_url=tweet_url)
            tweet = fetch_tweet(tweet_url)
            update_job(job_id, tweet_text=tweet["text"], tweet_author=tweet["author"],
                       tweet_author_name=tweet.get("author_name", ""))
            print(f"[{job_id}] tweet: {tweet['text'][:80]}", flush=True)

        # Step 2: Generate script（保存済みかつシーン数が一致すればスキップ）
        EXPECTED_SCENES = 8
        cached_script = saved.get("script")
        cached_scenes_count = len(cached_script.get("scenes", [])) if cached_script else 0
        if cached_script and cached_scenes_count == EXPECTED_SCENES:
            script = cached_script
            print(f"[{job_id}] script: reusing cached '{script.get('title')}' ({cached_scenes_count} scenes)", flush=True)
        else:
            if cached_script:
                print(f"[{job_id}] script: cached has {cached_scenes_count} scenes (expected {EXPECTED_SCENES}), regenerating", flush=True)
            print(f"[{job_id}] generating script...", flush=True)
            update_job(job_id, status="scripting", progress=25)
            script = generate_script(tweet, video_style=resolved_style)
            update_job(job_id, script=script, title=script.get("title"))
            print(f"[{job_id}] script: {script.get('title')} ({len(script.get('scenes', []))} scenes)", flush=True)
            # スクリプトが変わったので画像キャッシュをクリア
            import shutil as _shutil
            assets_dir_old = job_dir / "assets"
            if assets_dir_old.exists():
                _shutil.rmtree(assets_dir_old)
                print(f"[{job_id}] cleared old image cache", flush=True)

        scenes = script.get("scenes") or []

        if mode == "wan":
            # Step 3 (Wan): TTS narration
            from tts_gen import generate_scene_narration_audio
            print(f"[{job_id}] generating TTS narration...", flush=True)
            update_job(job_id, status="imaging", progress=35)
            narration_path = job_dir / "narration.mp3"
            generate_scene_narration_audio(scenes, job_dir)

            # Step 4 (Wan): Wan2.1 AI video generation
            print(f"[{job_id}] generating Wan2.1 videos ({len(scenes)} scenes)...", flush=True)
            update_job(job_id, status="imaging", progress=40)
            video_urls = wan_gen.generate_wan_videos(scenes)
            update_job(job_id, image_count=len(video_urls), wan_video_urls=video_urls)
            print(f"[{job_id}] wan videos: {len(video_urls)} urls", flush=True)

            # Step 5 (Wan): ffmpeg concat + audio
            print(f"[{job_id}] ffmpeg concat...", flush=True)
            update_job(job_id, status="rendering", progress=75)
            output_path = job_dir / "output.mp4"
            wan_gen.concat_with_audio(video_urls, narration_path, output_path, script)

            thumb_path = job_dir / "thumbnail.jpg"
            try:
                generate_thumbnail(output_path, thumb_path, title=script.get("title"))
            except Exception as exc:
                print(f"[{job_id}] thumbnail skipped: {exc}", flush=True)
            mark_job_done(job_id, output_path, thumb_path)
            print(f"[{job_id}] done (wan): {output_path}", flush=True)

        else:
            # Step 3: Generate images（シーンごとに既存ファイルがあればスキップ）
            assets_dir = job_dir / "assets"
            assets_dir.mkdir(parents=True, exist_ok=True)

            image_paths = []
            needs_new_image = False
            for scene in scenes:
                idx = scene.get("index", len(image_paths))
                out = assets_dir / f"scene_{idx:02d}.png"
                if out.exists() and out.stat().st_size > 0:
                    image_paths.append(out)
                else:
                    needs_new_image = True
                    break

            if not needs_new_image and len(image_paths) == len(scenes):
                print(f"[{job_id}] images: reusing {len(image_paths)} cached files", flush=True)
            else:
                print(f"[{job_id}] generating images ({len(image_paths)}/{len(scenes)} cached)...", flush=True)
                update_job(job_id, status="imaging", progress=40)
                image_paths = []
                for scene in scenes:
                    idx = scene.get("index", len(image_paths))
                    out = assets_dir / f"scene_{idx:02d}.png"
                    if out.exists() and out.stat().st_size > 0:
                        print(f"  [image] scene {idx}: reusing cached", flush=True)
                        image_paths.append(out)
                    else:
                        prompt = scene.get("image_prompt", "cinematic vertical shot, beautiful scene")
                        print(f"  [image] scene {idx}: {prompt[:60]}...", flush=True)
                        if idx > 0:
                            time.sleep(3)
                        path = generate_image(prompt, out)
                        image_paths.append(path)
                update_job(job_id, image_count=len(image_paths))
                print(f"[{job_id}] images: {len(image_paths)} files", flush=True)

            # Step 4: Render video
            print(f"[{job_id}] rendering video...", flush=True)
            update_job(job_id, status="rendering", progress=75)
            video_path = generate_video(script, image_paths, job_dir, vtuber_mode=vtuber_mode)
            thumb_path = job_dir / "thumbnail.jpg"

            mark_job_done(job_id, video_path, thumb_path)
            print(f"[{job_id}] done: {video_path}", flush=True)

    except Exception as exc:
        tb = traceback.format_exc()
        print(f"[{job_id}] ERROR: {exc}\n{tb}", flush=True)
        update_job(job_id, status="error", error=str(exc), traceback=tb)

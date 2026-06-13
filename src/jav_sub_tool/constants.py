APP_NAME = "JAVSubTool"
APP_ORG = "JAVSubTool"
APP_VERSION = "0.2.0"

AUDIO_EXTS = ["mp3", "wav", "flac", "m4a", "aac", "ogg", "wma"]
VIDEO_EXTS = ["mp4", "mkv", "avi", "mov", "webm", "flv", "wmv"]
ALL_EXTS = AUDIO_EXTS + VIDEO_EXTS
ALL_EXTS_SET = {f".{e}" for e in ALL_EXTS}

SUB_FORMATS = ["srt", "vtt", "lrc", "txt"]
DEFAULT_SUB_FORMATS = ["srt", "vtt", "lrc"]

DEVICES = ["auto", "cuda", "cpu", "amd"]
COMPUTE_TYPES = ["auto", "bfloat16", "float16", "int8_float16", "int8", "float32", "int16"]
LOG_LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR"]

SETTINGS_FILE = "gui_settings.json"

WORKFLOW_MODES = ["restore_only", "restore_and_subtitle", "subtitle_only"]
WORKFLOW_MODE_LABELS = {
    "restore_only": "仅修复",
    "restore_and_subtitle": "修复+字幕",
    "subtitle_only": "仅字幕",
}

DETECTION_MODELS = [
    "rfdetr-v5",
    "rfdetr-v4",
    "rfdetr-v3",
    "rfdetr-v2",
    "lada-yolo-v2",
    "lada-yolo-v4",
]

SECONDARY_RESTORATION = ["none", "unet-4x", "tvai", "rtx-super-res"]
DENOISE_STRENGTHS = ["none", "low", "medium", "high"]
DENOISE_STEPS = ["after_primary", "after_secondary"]
FILE_CONFLICT_MODES = ["auto_rename", "overwrite", "skip"]
FILE_CONFLICT_LABELS = {
    "auto_rename": "自动重命名",
    "overwrite": "覆盖",
    "skip": "跳过",
}

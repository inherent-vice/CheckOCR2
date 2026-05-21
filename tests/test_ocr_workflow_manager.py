from __future__ import annotations

import json
import logging
import queue
from pathlib import Path
from types import SimpleNamespace

import pytest
from PIL import Image

from checkocr2 import data_manager as data_manager_module
from checkocr2.models import (
    CODE_COL,
    DATE_COL,
    NAME_COL,
    RATE_COL,
    STATUS_COL,
    STATUS_DONE,
    STATUS_STOPPED,
)
from checkocr2.run_report import create_run_report


class DummySettings:
    def __init__(self, values=None):
        self.values = values or {}

    def get_advanced(self, key, default=None):
        return self.values.get(key, default)

    def set_advanced(self, key, value):
        self.values[key] = value


def make_workflow_manager(ocr_module):
    events = queue.Queue()
    data_manager = ocr_module.DataManager(
        app_ref=None,
        logger=logging.getLogger("tests.ocr.data"),
        message_queue=events,
    )
    manager = ocr_module.OCRWorkflowManager(
        app_ref=None,
        logger=logging.getLogger("tests.ocr.workflow"),
        message_queue=events,
        work_controller=ocr_module.WorkController(),
        settings_manager=DummySettings(),
        data_manager=data_manager,
    )
    return manager, events


def test_workflow_manager_accepts_injected_export_dialogs(
    ocr_module,
    ocr_workflow_module,
):
    show_error = object()
    show_info = object()
    manager, _events = make_workflow_manager(ocr_module)

    injected = ocr_module.OCRWorkflowManager(
        app_ref=manager.app,
        logger=manager.logger,
        message_queue=manager.message_queue,
        work_controller=manager.work_controller,
        settings_manager=manager.settings_manager,
        data_manager=manager.data_manager,
        show_export_error=show_error,
        show_export_info=show_info,
    )

    assert injected.show_export_error is show_error
    assert injected.show_export_info is show_info
    assert not hasattr(ocr_workflow_module, "messagebox")


def test_date_text_cleaning_characterizes_existing_formats(ocr_module):
    manager, _events = make_workflow_manager(ocr_module)

    assert manager._clean_date_text_internal("2024-05-01") == "2024/05/01"
    assert manager._clean_date_text_internal("24.05.01") == "2024/05/01"
    assert manager._clean_date_text_internal("69/12/31") == "2069/12/31"
    assert manager._clean_date_text_internal("70/01/01") == "1970/01/01"
    assert manager._clean_date_text_internal("not a date") == "not a date"


def test_rate_text_cleaning_characterizes_existing_formats(ocr_module):
    manager, _events = make_workflow_manager(ocr_module)

    assert manager._clean_rate_text_internal("3.5%") == "3.5000"
    assert manager._clean_rate_text_internal("350") == "3.5000"
    assert manager._clean_rate_text_internal("12,500") == "12.5000"


def test_rate_text_cleaning_uses_settings_precision(ocr_module):
    manager, _events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings({"rate_decimal_places": 3})

    assert manager._clean_rate_text_internal("3.5%") == "3.500"
    assert manager._analyze_rate_results_internal("3.5%", "금리") == "3.500"
    assert manager._clean_rate_text_internal("rate: 0.25%") == "0.250"


@pytest.mark.parametrize(
    (
        "method_name",
        "raw_text",
        "field_name",
        "expected_value",
        "expected_log_events",
    ),
    [
        (
            "_analyze_date_results_internal",
            None,
            None,
            "",
            [("[날짜] 텍스트가 비어있습니다.", "DEBUG")],
        ),
        (
            "_analyze_date_results_internal",
            "2026-05-08",
            "결제일",
            "2026/05/08",
            [
                ("[결제일] 원본 텍스트: '2026-05-08'", "DEBUG"),
                ("[결제일] 유효한 날짜: '2026/05/08'", "DEBUG"),
            ],
        ),
        (
            "_analyze_date_results_internal",
            "not a date",
            None,
            "",
            [
                ("[날짜] 원본 텍스트: 'not a date'", "DEBUG"),
                ("[날짜] 유효하지 않은 날짜 형식: 'not a date' (원본: 'not a date')", "DEBUG"),
            ],
        ),
        (
            "_analyze_rate_results_internal",
            "   ",
            None,
            "",
            [("[금리] 텍스트가 비어있습니다.", "DEBUG")],
        ),
        (
            "_analyze_rate_results_internal",
            "3.5%",
            "표면금리",
            "3.5000",
            [
                ("[표면금리] 원본 텍스트: '3.5%'", "DEBUG"),
                ("[표면금리] 유효한 금리: '3.5000'", "DEBUG"),
            ],
        ),
        (
            "_analyze_rate_results_internal",
            "rate",
            None,
            "",
            [
                ("[금리] 원본 텍스트: 'rate'", "DEBUG"),
                ("[금리] 유효하지 않은 금리 형식: '' (원본: 'rate')", "DEBUG"),
            ],
        ),
    ],
)
def test_date_and_rate_analysis_wrappers_emit_legacy_logs(
    ocr_module,
    method_name,
    raw_text,
    field_name,
    expected_value,
    expected_log_events,
):
    manager, events = make_workflow_manager(ocr_module)

    analyze = getattr(manager, method_name)
    if field_name is None:
        result = analyze(raw_text)
    else:
        result = analyze(raw_text, field_name)

    assert result == expected_value
    assert list(events.queue) == [("log", message, level) for message, level in expected_log_events]


def test_image_upscaling_resizes_pil_images_without_ocr(ocr_module):
    manager, _events = make_workflow_manager(ocr_module)
    source = Image.new("RGB", (8, 5), "white")

    disabled = manager._apply_image_upscaling(source, False, 4.0, "LANCZOS")
    upscaled = manager._apply_image_upscaling(source, True, 2.5, "BILINEAR")

    assert disabled is source
    assert upscaled.size == (20, 12)
    assert source.size == (8, 5)


def test_image_upscaling_logs_only_when_resized(ocr_module):
    manager, events = make_workflow_manager(ocr_module)
    source = Image.new("RGB", (8, 5), "white")

    manager._apply_image_upscaling(source, False, 4.0, "LANCZOS")
    manager._apply_image_upscaling(source, True, 2.5, "BILINEAR")

    assert list(events.queue) == [
        ("log", "이미지 업스케일링 완료: 8x5 → 20x12 (BILINEAR)", "DEBUG")
    ]


def test_image_upscaling_failure_logs_and_returns_original_object(ocr_module):
    manager, events = make_workflow_manager(ocr_module)
    exception_messages = []
    manager.logger = SimpleNamespace(exception=exception_messages.append)
    source = object()

    result = manager._apply_image_upscaling(source, True, 2.0, "LANCZOS")

    assert result is source
    event = events.get_nowait()
    assert event[0] == "log"
    assert "이미지 업스케일링 실패" in event[1]
    assert event[2] == "WARNING"
    assert exception_messages == ["이미지 업스케일링 중 예외 발생"]


def test_image_upscaling_accepts_path_input_and_logs_when_resized(
    ocr_module,
    tmp_path,
):
    manager, events = make_workflow_manager(ocr_module)
    image_path = tmp_path / "crop.png"
    Image.new("RGB", (8, 5), "white").save(image_path)

    disabled = manager._apply_image_upscaling(str(image_path), False, 4.0, "LANCZOS")
    resized = manager._apply_image_upscaling(str(image_path), True, 2.0, "UNKNOWN")

    assert disabled.size == (8, 5)
    assert resized.size == (16, 10)
    assert list(events.queue) == [("log", "이미지 업스케일링 완료: 8x5 → 16x10 (UNKNOWN)", "DEBUG")]


def test_image_upscaling_path_load_failure_keeps_legacy_reraise_after_warning(
    ocr_module,
    tmp_path,
):
    manager, events = make_workflow_manager(ocr_module)
    exception_messages = []
    manager.logger = SimpleNamespace(exception=exception_messages.append)

    with pytest.raises(OSError):
        manager._apply_image_upscaling(str(tmp_path / "missing.png"), True, 2.0, "LANCZOS")

    event = events.get_nowait()
    assert event[0] == "log"
    assert "이미지 업스케일링 실패" in event[1]
    assert event[2] == "WARNING"
    assert exception_messages == ["이미지 업스케일링 중 예외 발생"]


def test_extract_text_uses_detail_one_confidence_when_enabled(ocr_module):
    manager, _events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings(
        {
            "upscaling_enabled": False,
            "ocr_detail_level": 1,
            "min_date_confidence": 0.8,
        }
    )

    class FakeReader:
        def __init__(self, results):
            self.results = results
            self.calls = []

        def readtext(self, image, detail=0, **kwargs):
            self.calls.append((detail, kwargs))
            return self.results

    manager.ocr_reader = FakeReader([(None, "2026-05-08", 0.9)])

    result = manager._extract_text_with_ocr_attempts_internal(
        Image.new("RGB", (8, 8), "white"),
        manager._analyze_date_results_internal,
        "날짜",
        save_details=False,
    )

    assert result == "2026/05/08"
    assert manager.ocr_reader.calls == [(1, {})]
    assert manager._last_ocr_confidences == {"date_confidence": 0.9}


def test_extract_text_rejects_detail_one_below_confidence_threshold(ocr_module):
    manager, events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings(
        {
            "upscaling_enabled": False,
            "ocr_detail_level": 1,
            "min_date_confidence": 0.8,
        }
    )

    class FakeReader:
        def readtext(self, image, detail=0, **kwargs):
            return [(None, "2026-05-08", 0.5)]

    manager.ocr_reader = FakeReader()

    result = manager._extract_text_with_ocr_attempts_internal(
        Image.new("RGB", (8, 8), "white"),
        manager._analyze_date_results_internal,
        "날짜",
        save_details=False,
    )

    assert result == ""
    assert manager._last_ocr_confidences == {"date_confidence": 0.5}
    assert any(
        event[0] == "log" and "confidence below threshold" in event[1]
        for event in list(events.queue)
    )


def test_extract_text_handles_ocr_engine_errors_as_blank_field(ocr_module):
    manager, events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings({"upscaling_enabled": False})

    class FailingReader:
        def readtext(self, image, detail=0, **kwargs):
            raise RuntimeError("opencv failed")

    manager.ocr_reader = FailingReader()

    result = manager._extract_text_with_ocr_attempts_internal(
        Image.new("RGB", (8, 8), "white"),
        manager._analyze_date_results_internal,
        "날짜",
        save_details=False,
    )

    assert result == ""
    assert any(event[0] == "log" and "readtext failed" in event[1] for event in list(events.queue))


def test_extract_text_records_blank_fallback_metadata(ocr_module):
    from checkocr2.ocr_engine import BlankFallbackOcrReader

    manager, _events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings({"upscaling_enabled": False})

    class Reader:
        def __init__(self, result):
            self.result = result

        def readtext(self, image, detail=0, **kwargs):
            return self.result

    manager.ocr_reader = BlankFallbackOcrReader(Reader([""]), Reader(["2026-05-08"]))

    result = manager._extract_text_with_ocr_attempts_internal(
        Image.new("RGB", (8, 8), "white"),
        manager._analyze_date_results_internal,
        "?좎쭨",
        save_details=False,
    )

    assert result == "2026/05/08"
    assert manager._last_ocr_fallbacks["date_fallback_count"] == 1
    assert manager._last_ocr_fallbacks["actual_ocr_engine"] == "paddle"
    assert manager._last_ocr_fallbacks["ocr_fallback_engine"] == "easyocr"


def test_extract_text_detail_zero_ignores_confidence_threshold_for_parity(ocr_module):
    manager, _events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings(
        {
            "upscaling_enabled": False,
            "ocr_detail_level": 0,
            "min_date_confidence": 0.8,
        }
    )

    class FakeReader:
        def __init__(self):
            self.calls = []

        def readtext(self, image, detail=0, **kwargs):
            self.calls.append((detail, kwargs))
            return ["2026-05-08"]

    manager.ocr_reader = FakeReader()

    result = manager._extract_text_with_ocr_attempts_internal(
        Image.new("RGB", (8, 8), "white"),
        manager._analyze_date_results_internal,
        "날짜",
        save_details=False,
    )

    assert result == "2026/05/08"
    assert manager.ocr_reader.calls == [(0, {})]
    assert manager._last_ocr_confidences == {}


def test_ocr_runtime_option_wrappers_delegate_to_package_helpers(
    ocr_module, ocr_workflow_module, monkeypatch
):
    manager, _events = make_workflow_manager(ocr_module)
    calls = []

    monkeypatch.setattr(
        ocr_workflow_module,
        "ocr_detail_level",
        lambda settings_manager: calls.append(("detail", settings_manager)) or 1,
    )
    monkeypatch.setattr(
        ocr_workflow_module,
        "minimum_confidence",
        lambda settings_manager, field_key: calls.append(
            ("confidence", settings_manager, field_key)
        )
        or 0.75,
    )

    assert manager._ocr_detail_level() == 1
    assert manager._minimum_confidence("date") == 0.75
    assert calls == [
        ("detail", manager.settings_manager),
        ("confidence", manager.settings_manager, "date"),
    ]


def test_extract_text_preserves_workflow_module_alias_injection(
    ocr_module, ocr_workflow_module, monkeypatch
):
    manager, events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings(
        {
            "upscaling_enabled": False,
            "ocr_detail_level": 1,
            "min_date_confidence": 0.8,
        }
    )
    calls = []

    class FakeReader:
        def readtext(self, image, detail=0, **kwargs):
            calls.append(("read", image, detail, kwargs))
            return ["reader-result"]

    monkeypatch.setattr(
        ocr_workflow_module,
        "np",
        SimpleNamespace(array=lambda image: calls.append(("array", image.size)) or "legacy-array"),
    )
    monkeypatch.setattr(
        ocr_workflow_module,
        "extract_text_with_confidence",
        lambda results, detail: calls.append(("extract", results, detail)) or ("2026-05-08", 0.4),
    )
    monkeypatch.setattr(
        ocr_workflow_module,
        "confidence_is_accepted",
        lambda confidence, threshold: calls.append(("accept", confidence, threshold)) or False,
    )
    monkeypatch.setattr(
        ocr_workflow_module,
        "normalize_confidence_threshold",
        lambda threshold: calls.append(("normalize", threshold)) or 0.8,
    )
    manager.ocr_reader = FakeReader()

    result = manager._extract_text_with_ocr_attempts_internal(
        Image.new("RGB", (8, 8), "white"),
        manager._analyze_date_results_internal,
        "날짜",
        save_details=False,
    )

    assert result == ""
    assert ("array", (8, 8)) in calls
    assert ("read", "legacy-array", 1, {}) in calls
    assert ("extract", ["reader-result"], 1) in calls
    assert ("accept", 0.4, 0.8) in calls
    assert ("normalize", 0.8) in calls
    assert any(
        event[0] == "log" and "confidence below threshold" in event[1]
        for event in list(events.queue)
    )


def test_extract_text_uses_temp_cleanup_helper_for_string_sources(
    ocr_module,
    ocr_workflow_module,
    monkeypatch,
    tmp_path,
):
    manager, events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings({"upscaling_enabled": False})
    image_path = tmp_path / "ABC_date.png"
    Image.new("RGB", (8, 8), "white").save(image_path)
    cleanup_calls = []

    class FakeReader:
        def readtext(self, image, detail=0, **kwargs):
            return ["2026-05-08"]

    def fake_cleanup(image_source, *, save_details, field_name):
        cleanup_calls.append((image_source, save_details, field_name))
        return SimpleNamespace(log_event=("cleanup log", "DEBUG"))

    manager.ocr_reader = FakeReader()
    monkeypatch.setattr(ocr_workflow_module, "cleanup_temp_ocr_image", fake_cleanup)

    result = manager._extract_text_with_ocr_attempts_internal(
        str(image_path),
        manager._analyze_date_results_internal,
        "날짜",
        save_details=False,
    )

    assert result == "2026/05/08"
    assert cleanup_calls == [(str(image_path), False, "날짜")]
    assert ("log", "cleanup log", "DEBUG") in list(events.queue)


def test_extract_text_records_timing_before_cleanup_failure(
    ocr_module, ocr_workflow_module, monkeypatch, tmp_path
):
    manager, _events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings({"upscaling_enabled": False})
    image_path = tmp_path / "ABC_date.png"
    Image.new("RGB", (8, 8), "white").save(image_path)

    class FakeReader:
        def readtext(self, image, detail=0, **kwargs):
            return ["2026-05-08"]

    def fail_cleanup(*_args, **_kwargs):
        raise RuntimeError("cleanup failed")

    manager.ocr_reader = FakeReader()
    monkeypatch.setattr(ocr_workflow_module, "cleanup_temp_ocr_image", fail_cleanup)

    with pytest.raises(RuntimeError, match="cleanup failed"):
        manager._extract_text_with_ocr_attempts_internal(
            str(image_path),
            manager._analyze_date_results_internal,
            "날짜",
            save_details=False,
        )

    assert "date_image_load_ms" in manager._last_ocr_timings
    assert "date_total_ms" in manager._last_ocr_timings


def test_process_single_ocr_wrapper_delegates_to_pair_helper(
    ocr_module, ocr_workflow_module, monkeypatch
):
    manager, _events = make_workflow_manager(ocr_module)
    calls = []

    monkeypatch.setattr(
        ocr_workflow_module,
        "process_ocr_image_pair",
        lambda *args, **kwargs: calls.append((args, kwargs)) or ("date", "rate"),
    )

    result = manager._process_single_ocr_internal("date-image", "rate-image", save_details=True)

    assert result == ("date", "rate")
    assert calls
    assert calls[0][0] == ("date-image", "rate-image")
    assert calls[0][1]["save_details"] is True
    assert calls[0][1]["extract_text"] == manager._extract_text_with_ocr_attempts_internal
    assert calls[0][1]["analyze_date"] == manager._analyze_date_results_internal
    assert calls[0][1]["analyze_rate"] == manager._analyze_rate_results_internal
    assert calls[0][1]["logger"] is manager.logger


def test_capture_screenshots_saves_full_area_only_when_detail_enabled(
    ocr_module,
    ocr_workflow_module,
    monkeypatch,
    tmp_path,
):
    manager, _events = make_workflow_manager(ocr_module)
    saved_paths = []
    captured_regions = []

    class FakeScreenshot:
        def __init__(self, region):
            self.region = region

        def save(self, path):
            saved_paths.append(str(path))

    def fake_screenshot(region):
        captured_regions.append(region)
        return FakeScreenshot(region)

    monkeypatch.setattr(ocr_workflow_module, "copy_text", lambda _text: None)
    monkeypatch.setattr(ocr_workflow_module, "click", lambda *args, **kwargs: None)
    monkeypatch.setattr(ocr_workflow_module, "hotkey", lambda *args: None)
    monkeypatch.setattr(ocr_workflow_module, "screenshot", fake_screenshot)
    coords = {
        "click": (1, 1),
        "all": (0, 0, 20, 20),
        "date": (1, 2, 5, 6),
        "rate": (7, 8, 12, 13),
    }

    date_image, rate_image = manager._capture_screenshots_internal(
        "A001",
        tmp_path,
        coords,
        paste_d=0,
        load_d=0,
        save_details=False,
    )

    assert isinstance(date_image, FakeScreenshot)
    assert isinstance(rate_image, FakeScreenshot)
    assert captured_regions == [(1, 2, 4, 4), (7, 8, 5, 5)]
    assert saved_paths == []
    assert manager._last_capture_timing["capture_all_ms"] == 0.0
    assert manager._last_capture_timing["save_all_ms"] == 0.0
    assert "capture_total_ms" in manager._last_capture_timing
    assert "click_ms" in manager._last_capture_timing

    captured_regions.clear()
    manager._capture_screenshots_internal(
        "A001",
        tmp_path,
        coords,
        paste_d=0,
        load_d=0,
        save_details=True,
    )

    assert [Path(path).name for path in saved_paths] == [
        "A001.png",
        "A001_date.png",
        "A001_rate.png",
    ]
    assert captured_regions == [(0, 0, 20, 20), (1, 2, 4, 4), (7, 8, 5, 5)]


def test_execute_workflow_writes_run_report_with_row_timing(
    ocr_module, ocr_workflow_module, monkeypatch, tmp_path
):
    manager, _events = make_workflow_manager(ocr_module)
    manager.ocr_reader = object()
    manager.data_manager.excel_data = [
        {
            CODE_COL: "A001",
            NAME_COL: "Alpha",
            DATE_COL: "",
            RATE_COL: "",
            STATUS_COL: "",
        }
    ]

    class DummyVar:
        def get(self):
            return str(tmp_path / "source.xlsx")

    class DummyApp:
        input_excel_path = DummyVar()

    ocr_outputs = iter([["2026-05-08"], ["3.5"]])
    monkeypatch.setattr(ocr_workflow_module, "copy_text", lambda _text: None)
    monkeypatch.setattr(ocr_workflow_module, "click", lambda *args, **kwargs: None)
    monkeypatch.setattr(ocr_workflow_module, "hotkey", lambda *args: None)
    monkeypatch.setattr(
        ocr_workflow_module,
        "screenshot",
        lambda region: Image.new("RGB", (20, 20), "white"),
    )
    monkeypatch.setattr(
        ocr_workflow_module,
        "read_ocr_text",
        lambda *args, **kwargs: next(ocr_outputs),
    )
    manager.app = DummyApp()
    ui_settings = {
        "delays": {"paste": 0, "loading": 0},
        "click_point": (1, 1),
        "all_area": (0, 0, 20, 20),
        "date_area": (0, 0, 10, 10),
        "rate_area": (10, 10, 20, 20),
    }

    manager.execute_ocr_workflow_threaded(ui_settings, str(tmp_path), save_detail_images_bool=False)

    report_path = tmp_path / "source_run_report.json"
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["summary"]["processed_count"] == 1
    assert report["rows"][0]["date"] == "2026/05/08"
    assert report["rows"][0]["rate"] == "3.5000"
    assert "capture_timing_ms" in report["rows"][0]["timing_ms"]
    assert "ocr_timing_ms" in report["rows"][0]["timing_ms"]
    assert "update_ms" in report["rows"][0]["timing_ms"]
    assert report["rows"][0]["timing_ms"]["row_total_ms"] > 0


def test_execute_workflow_forwards_prepared_run_setup_to_capture(
    ocr_module,
    monkeypatch,
    tmp_path,
):
    manager, _events = make_workflow_manager(ocr_module)
    manager.ocr_reader = object()
    manager.data_manager.excel_data = [
        {
            CODE_COL: "A001",
            NAME_COL: "Alpha",
            DATE_COL: "",
            RATE_COL: "",
            STATUS_COL: "",
        }
    ]
    input_excel_path = str(tmp_path / "source workbook.xlsx")

    class DummyVar:
        def get(self):
            return input_excel_path

    class DummyApp:
        input_excel_path = DummyVar()

    capture_calls = []
    date_image = object()
    rate_image = object()

    def capture(stock_code, save_folder, coords, paste_d, load_d, save_details):
        capture_calls.append(
            {
                "stock_code": stock_code,
                "save_folder": save_folder,
                "coords": coords,
                "paste_d": paste_d,
                "load_d": load_d,
                "save_details": save_details,
            }
        )
        return date_image, rate_image

    process_calls = []

    def process_single_ocr(date_img, rate_img, save_details):
        process_calls.append((date_img, rate_img, save_details))
        return "2026/05/08", "3.500"

    manager.app = DummyApp()
    monkeypatch.setattr(manager, "_capture_screenshots_internal", capture)
    monkeypatch.setattr(manager, "_process_single_ocr_internal", process_single_ocr)
    ui_settings = {
        "delays": {"paste": 0.35, "loading": 1.25},
        "click_point": (3, 4),
        "all_area": (0, 0, 20, 20),
        "date_area": (1, 2, 10, 11),
        "rate_area": (12, 13, 20, 21),
    }

    manager.execute_ocr_workflow_threaded(ui_settings, str(tmp_path), save_detail_images_bool=True)

    expected_save_folder = str(tmp_path / "source workbook")
    assert capture_calls == [
        {
            "stock_code": "A001",
            "save_folder": expected_save_folder,
            "coords": {
                "click": (3, 4),
                "all": (0, 0, 20, 20),
                "date": (1, 2, 10, 11),
                "rate": (12, 13, 20, 21),
            },
            "paste_d": 0.35,
            "load_d": 1.25,
            "save_details": True,
        }
    ]
    assert process_calls == [(date_image, rate_image, True)]
    assert Path(expected_save_folder).is_dir()
    assert manager._current_run_report_path == tmp_path / "source workbook_run_report.json"


def test_execute_workflow_writes_detail_one_confidence_to_run_report(
    ocr_module,
    ocr_workflow_module,
    monkeypatch,
    tmp_path,
):
    manager, _events = make_workflow_manager(ocr_module)
    manager.settings_manager = DummySettings(
        {
            "upscaling_enabled": False,
            "ocr_detail_level": 1,
            "min_date_confidence": 0.0,
            "min_rate_confidence": 0.0,
        }
    )
    manager.ocr_reader = object()
    manager.data_manager.excel_data = [
        {
            CODE_COL: "A001",
            NAME_COL: "Alpha",
            DATE_COL: "",
            RATE_COL: "",
            STATUS_COL: "",
        }
    ]

    class DummyVar:
        def get(self):
            return str(tmp_path / "source.xlsx")

    class DummyApp:
        input_excel_path = DummyVar()

    ocr_outputs = iter([[(None, "2026-05-08", 0.91)], [(None, "3.5", 0.82)]])
    monkeypatch.setattr(ocr_workflow_module, "copy_text", lambda _text: None)
    monkeypatch.setattr(ocr_workflow_module, "click", lambda *args, **kwargs: None)
    monkeypatch.setattr(ocr_workflow_module, "hotkey", lambda *args: None)
    monkeypatch.setattr(
        ocr_workflow_module,
        "screenshot",
        lambda region: Image.new("RGB", (20, 20), "white"),
    )
    monkeypatch.setattr(
        ocr_workflow_module,
        "read_ocr_text",
        lambda *args, **kwargs: next(ocr_outputs),
    )
    manager.app = DummyApp()
    ui_settings = {
        "delays": {"paste": 0, "loading": 0},
        "click_point": (1, 1),
        "all_area": (0, 0, 20, 20),
        "date_area": (0, 0, 10, 10),
        "rate_area": (10, 10, 20, 20),
    }

    manager.execute_ocr_workflow_threaded(ui_settings, str(tmp_path), save_detail_images_bool=False)

    report = json.loads((tmp_path / "source_run_report.json").read_text(encoding="utf-8"))
    assert report["rows"][0]["ocr_confidence"] == {
        "date_confidence": 0.91,
        "rate_confidence": 0.82,
    }
    assert "ocr_confidence" not in report["rows"][0]["timing_ms"]


def test_stopped_workflow_report_uses_final_stopped_status(ocr_module, monkeypatch, tmp_path):
    manager, _events = make_workflow_manager(ocr_module)
    manager.ocr_reader = object()
    manager.data_manager.excel_data = [
        {CODE_COL: "A001", NAME_COL: "Alpha", DATE_COL: "", RATE_COL: "", STATUS_COL: ""}
    ]

    class DummyVar:
        def get(self):
            return str(tmp_path / "source.xlsx")

    class DummyApp:
        input_excel_path = DummyVar()

    def stop_after_capture(*args, **kwargs):
        manager.work_controller.stop_work()
        return Image.new("RGB", (10, 10), "white"), Image.new("RGB", (10, 10), "white")

    manager.app = DummyApp()
    monkeypatch.setattr(manager, "_capture_screenshots_internal", stop_after_capture)
    ui_settings = {
        "delays": {"paste": 0, "loading": 0},
        "click_point": (1, 1),
        "all_area": (0, 0, 20, 20),
        "date_area": (0, 0, 10, 10),
        "rate_area": (10, 10, 20, 20),
    }

    manager.execute_ocr_workflow_threaded(ui_settings, str(tmp_path), save_detail_images_bool=False)

    report = json.loads((tmp_path / "source_run_report.json").read_text(encoding="utf-8"))
    assert report["summary"]["stopped"] is True
    assert report["summary"]["status_counts"] == {STATUS_STOPPED: 1}
    assert report["rows"][0]["status"] == STATUS_STOPPED


def test_finalize_export_report_records_failure_when_old_output_exists(
    ocr_module, monkeypatch, tmp_path
):
    rows = [
        {
            CODE_COL: "A001",
            NAME_COL: "Alpha",
            DATE_COL: "2026/05/08",
            RATE_COL: "3.500",
            STATUS_COL: STATUS_DONE,
        }
    ]
    manager, _events = make_workflow_manager(ocr_module)
    manager.data_manager.excel_data = rows
    manager._current_run_report = create_run_report(
        output_dir=str(tmp_path),
        input_excel_path=str(tmp_path / "source.xlsx"),
        total_items=1,
        save_detail_images=False,
    )
    manager._current_run_report["rows"] = [{"index": 0, "timing_ms": {"row_total_ms": 1.0}}]
    manager._current_run_report["summary"]["processed_count"] = 1
    manager._current_run_report_path = tmp_path / "source_run_report.json"
    stale_output = tmp_path / "source_updated.xlsx"
    stale_output.write_text("stale output", encoding="utf-8")
    errors = []
    infos = []

    dummy_app = SimpleNamespace(
        data_manager=manager.data_manager,
        logger=logging.getLogger("tests.ocr.app"),
        ocr_workflow_manager=manager,
        work_controller=ocr_module.WorkController(),
        _finalize_processing_states=lambda: None,
        _ready_or_error_state=lambda: ocr_module.RuntimeState.READY,
        _set_runtime_state=lambda _state: None,
        refresh_grid_ui=lambda: None,
    )

    def fail_export_grid_rows(rows, output_path, *, rate_decimal_places=4):
        raise PermissionError("locked workbook")

    monkeypatch.setattr(data_manager_module, "export_grid_rows", fail_export_grid_rows)
    monkeypatch.setattr(
        ocr_module.messagebox, "showerror", lambda title, message: errors.append((title, message))
    )
    monkeypatch.setattr(
        ocr_module.messagebox, "showinfo", lambda title, message: infos.append((title, message))
    )

    ocr_module.CheckCaptureOCRApp._finalize_export_and_complete(
        dummy_app,
        str(tmp_path),
        str(tmp_path / "source.xlsx"),
        "done",
    )

    report = json.loads((tmp_path / "source_run_report.json").read_text(encoding="utf-8"))
    assert "Excel export failed: locked workbook" in report["errors"]
    assert report["summary"]["export_timing_ms"]["export_ms"] >= 0
    assert errors == [("Excel export failed", "Excel export failed: locked workbook")]
    assert infos == []

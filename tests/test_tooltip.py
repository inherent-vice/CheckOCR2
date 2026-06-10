from __future__ import annotations

from types import SimpleNamespace

from checkocr2.ui.tooltip import ToolTip


class FakeToplevel:
    def __init__(self, widget):
        self.widget = widget
        self.overrideredirect_calls = []
        self.geometry_calls = []
        self.attributes_calls = []
        self.destroyed = False

    def wm_overrideredirect(self, boolean):
        self.overrideredirect_calls.append(boolean)

    def wm_geometry(self, geometry):
        self.geometry_calls.append(geometry)

    def attributes(self, *args):
        self.attributes_calls.append(args)

    def destroy(self):
        self.destroyed = True


class FakeLabel:
    def __init__(self, master, **kwargs):
        self.master = master
        self.kwargs = kwargs
        self.pack_calls = []

    def pack(self, **kwargs):
        self.pack_calls.append(kwargs)


class FakeWidget:
    def __init__(self):
        self.bind_calls = []
        self.after_calls = []
        self.after_cancel_calls = []

    def bind(self, sequence, func):
        self.bind_calls.append((sequence, func))

    def after(self, delay, func):
        self.after_calls.append((delay, func))
        return "fake_timer_id"

    def after_cancel(self, id):
        self.after_cancel_calls.append(id)

    def winfo_exists(self):
        return 1

    def winfo_rootx(self):
        return 100

    def winfo_rooty(self):
        return 200

    def winfo_height(self):
        return 50


def test_tooltip_binds_events():
    widget = FakeWidget()
    ToolTip(widget, "Test Tooltip")

    bound_events = [seq for seq, _ in widget.bind_calls]
    assert "<Enter>" in bound_events
    assert "<Leave>" in bound_events
    assert "<ButtonPress>" in bound_events


def test_tooltip_enter_schedules_showtip():
    widget = FakeWidget()
    tooltip = ToolTip(widget, "Test Tooltip", delay=100)

    tooltip.enter()

    assert len(widget.after_calls) == 1
    assert widget.after_calls[0][0] == 100
    assert tooltip.id == "fake_timer_id"


def test_tooltip_leave_cancels_and_hides_tip(monkeypatch):
    widget = FakeWidget()
    tooltip = ToolTip(widget, "Test Tooltip")

    tooltip.enter()  # Set the id
    assert tooltip.id == "fake_timer_id"

    tooltip.tw = FakeToplevel(widget)  # Mock an active tooltip window

    tooltip.leave()

    assert len(widget.after_cancel_calls) == 1
    assert widget.after_cancel_calls[0] == "fake_timer_id"
    assert tooltip.id is None
    assert tooltip.tw is None


def test_tooltip_showtip_creates_toplevel_and_label(monkeypatch):
    widget = FakeWidget()
    tooltip = ToolTip(widget, "Test Tooltip")

    fake_tk = SimpleNamespace(Toplevel=FakeToplevel, Label=FakeLabel)
    monkeypatch.setattr("checkocr2.ui.tooltip.tk", fake_tk)

    tooltip.showtip()

    assert tooltip.tw is not None
    assert isinstance(tooltip.tw, FakeToplevel)
    assert tooltip.tw.overrideredirect_calls == [True]
    assert tooltip.tw.geometry_calls == ["+120+255"]  # rootx+20, rooty+height+5
    assert tooltip.tw.attributes_calls == [("-topmost", True)]

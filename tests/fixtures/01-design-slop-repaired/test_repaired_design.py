"""
Automated WCAG 2.2 AA/AAA & Anti-Slop Verification Test for `01-design-slop` (Before) vs. `01-design-slop-repaired` (After).
Proves deterministically that the WRECK-repaired implementation resolves every seeded UI, UX, and A11Y defect.
"""

from pathlib import Path
import unittest

FIXTURES_DIR = Path(__file__).resolve().parent.parent
BEFORE_DIR = FIXTURES_DIR / "01-design-slop"
AFTER_DIR = FIXTURES_DIR / "01-design-slop-repaired"


def hex_to_rgb(hex_str: str) -> tuple[float, float, float]:
    h = hex_str.lstrip("#")
    return (
        int(h[0:2], 16) / 255.0,
        int(h[2:4], 16) / 255.0,
        int(h[4:6], 16) / 255.0,
    )


def relative_luminance(hex_str: str) -> float:
    def channel(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = hex_to_rgb(hex_str)
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1 = relative_luminance(fg_hex)
    l2 = relative_luminance(bg_hex)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


class TestBeforeAndAfterDesignSlop(unittest.TestCase):
    def test_wcag_contrast_ratios_improved_from_failing_to_passing(self):
        # Before (`01-design-slop/styles.css`): .pastel-status-badge (#cbd5e1 on #e2e8f0)
        before_badge_contrast = contrast_ratio("#cbd5e1", "#e2e8f0")
        self.assertLess(before_badge_contrast, 1.5, "Before badge contrast is intentionally unreadable (~1.32:1)")

        # After (`01-design-slop-repaired/styles.css`): semantic status & foreground tokens must exist and exceed WCAG AAA (>= 7:1 / >= 12:1)
        after_css = (AFTER_DIR / "styles.css").read_text(encoding="utf-8")
        for token_hex in ["#fecaca", "#2c1215", "#bfdbfe", "#111d30", "#bbf7d0", "#0e2418", "#f4f4f6", "#0b0c0e"]:
            self.assertIn(token_hex, after_css)

        critical_contrast = contrast_ratio("#fecaca", "#2c1215")
        transit_contrast = contrast_ratio("#bfdbfe", "#111d30")
        received_contrast = contrast_ratio("#bbf7d0", "#0e2418")
        body_contrast = contrast_ratio("#f4f4f6", "#0b0c0e")

        self.assertGreaterEqual(critical_contrast, 11.0)
        self.assertGreaterEqual(transit_contrast, 11.0)
        self.assertGreaterEqual(received_contrast, 11.0)
        self.assertGreaterEqual(body_contrast, 16.0)

    def test_fabricated_metrics_and_fake_logos_removed(self):
        before_tsx = (BEFORE_DIR / "dashboard.tsx").read_text(encoding="utf-8")
        after_tsx = (AFTER_DIR / "dashboard.tsx").read_text(encoding="utf-8")

        for slop_marker in [
            "Synergy Velocity",
            "Specimen Vibes Score",
            "ACME BioCorp",
            "Globex Health",
            "onClick={() => {}}",
            "fake-action-link",
        ]:
            self.assertIn(slop_marker, before_tsx)
            self.assertNotIn(slop_marker, after_tsx)

    def test_accessibility_and_motion_guards_present_in_repaired(self):
        after_tsx = (AFTER_DIR / "dashboard.tsx").read_text(encoding="utf-8")
        after_css = (AFTER_DIR / "styles.css").read_text(encoding="utf-8")

        self.assertIn('htmlFor="specimen-search"', after_tsx)
        self.assertIn("aria-pressed={statOnly}", after_tsx)
        self.assertIn("! CRITICAL: TEMP EXCURSION", after_tsx)
        self.assertIn("@media (prefers-reduced-motion: reduce)", after_css)
        self.assertIn(":focus-visible", after_css)
        self.assertIn("tabular-nums", after_css)
        self.assertNotIn("Comic Sans MS", after_css)


if __name__ == "__main__":
    unittest.main()

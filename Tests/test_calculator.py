"""Browser tests for the automation calculator. Run from the repository root: python -m pytest tests -v"""
import math, os, random, re
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright

URL = (Path(__file__).resolve().parent.parent / "index.html").as_uri()

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        # A visible window on your computer; hidden on GitHub, which sets CI and has no screen.
        headless = bool(os.environ.get("CI"))
        b = p.chromium.launch(headless=headless, slow_mo=0 if headless else 100)
        yield b; b.close()

@pytest.fixture
def page(browser):
    pg = browser.new_page(viewport={"width": 1366, "height": 900}, accept_downloads=True)
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.route(re.compile("^https?://"), lambda r: r.abort())
    pg.goto(URL)
    yield pg
    assert not errors, errors
    assert not re.search(r"NaN|undefined|Infinity", pg.inner_text("main"))
    pg.close()

def example(pg, **values):
    pg.click("#reset"); pg.click("#try")
    for key, val in values.items():
        if key.endswith("U"): pg.select_option("#" + key, val)
        else: pg.fill("#" + key, str(val))
    return pg.inner_text("main")

def csv(pg):
    with pg.expect_download() as d: pg.click("#csv")
    return dict(line.split(",", 1) for line in Path(d.value.path()).read_text().splitlines())

def test_T01_starts_blank(page):
    assert "Enter three things" in page.inner_text("main")

@pytest.mark.parametrize("values,expected", [
    ({}, ["733.3 hours saved", "413.3 hours ahead", "129%", "$3,067 more"]),
    ({"doer": 20}, ["Cost reduced or avoided: $5,267"]),
    ({"stop": 900}, ["Cost reduced or avoided: $5,933"]),
    ({"project": 6}, ["26.7 hours behind", "-8%", "$5,067 more"]),
    ({"share": 50, "taskm": 4}, ["273.3 hours behind", "-85%"]),
    ({"effort": 30}, ["Not worth automating"]),
    ({"review": 40}, ["more hours a month"]),
    ({"manualH": 1}, ["of 300 hours"]),
], ids=["T02-sample", "T02b-higher-rate", "T03-tools-stop", "T04-short", "T05-task-ends", "T06-long-build", "T07-slow-check", "T08-hours"])
def test_scenarios(page, values, expected):
    text = example(page, **values)
    for e in expected: assert e in text

LIMITS = {"project": (1, 120), "runs": (1, 100000), "share": (1, 100), "taskm": (1, 120), "effort": (0, 1000),
          "people": (1, 200), "doer": (1, 625), "cost": (0, 100000), "extra": (0, 10000000), "days": (1, 31),
          "upkeep": (0, 10000), "running": (0, 1000000), "stop": (0, 1000000)}

@pytest.mark.parametrize("field", LIMITS, ids=lambda f: "T09-" + f)
def test_boundaries(page, field):
    low, high = LIMITS[field]
    for value, valid in [(low, True), (high, True), (high + 1, False), (-1, False), ("", False)]:
        example(page, **{field: value})
        assert (page.get_attribute("#" + field, "aria-invalid") == "false") == valid, (field, value)
        assert (page.locator("#charts .card").count() == 4) == valid, (field, value)

def test_T10_unusual_values_warn_but_calculate(page):
    for field, value in [("project", 61), ("manualH", 41), ("runs", 10001)]:
        example(page, **{field: value})
        assert page.locator(".warn").filter(has_text=re.compile("Over|Unusually")).count()
        assert page.locator("#charts .card").count() == 4

def test_T11_effort_units_agree(page):
    example(page); base = page.inner_text(".hero")
    for unit, value in [("hours", 320), ("days", 40)]:
        example(page, effortU=unit, effort=value)
        assert page.inner_text(".hero") == base

def test_T12_random_inputs_match_separate_calculation(page):
    rng = random.Random(7)
    for _ in range(100):
        v = dict(project=rng.randint(1, 60), taskm=rng.randint(1, 60), runs=rng.randint(1, 5000),
                 manual=rng.randint(1, 59), review=rng.randint(0, 59), share=rng.randint(1, 100),
                 effort=rng.randint(1, 20), people=rng.randint(1, 5), doer=rng.randint(1, 100), upkeep=rng.randint(0, 80),
                 running=rng.randint(0, 2000), extra=rng.randint(0, 5000), stop=rng.randint(0, 3000))
        example(page, **v); out = csv(page)
        build_hours = v["effort"] * 160
        use = max(0, min(v["project"], v["taskm"]) - build_hours / (v["people"] * 160))
        net = v["runs"] * (v["manual"] * v["share"] / 100 - v["review"]) / 60 - v["upkeep"]
        monthly = v["runs"] * (v["manual"] * v["share"] / 100 - v["review"]) / 60 * v["doer"] + v["stop"] - v["upkeep"] * 20 - v["running"]
        assert math.isclose(float(out["result_money"]), monthly * use - (build_hours * 20 + v["extra"]), abs_tol=1e-6), v

@pytest.mark.parametrize("field", [*LIMITS, "manual", "manualH", "review", "reviewH"], ids=lambda f: "T20-" + f)
def test_decimals_are_rejected(page, field):
    text = example(page, **{field: "1.5"})
    assert "whole number" in text + page.inner_text("#form")
    assert page.locator("#charts .card").count() == 0

def test_T13_reset(page):
    example(page); page.click("#reset")
    assert page.input_value("#share") == "" and "Enter three things" in page.inner_text("main")

def test_T14_every_chart_target_explains(page):
    example(page)
    for chart in range(4):
        targets = page.locator(f'.hit[data-c="{chart}"]')
        assert targets.count()
        for i in range(targets.count()):
            targets.nth(i).dispatch_event("click")
            assert page.inner_text(f"#info{chart}").strip()

def test_T15_keyboard_opens_explanation(page):
    example(page); page.focus('.hit[data-c="1"][data-i="0"]'); page.keyboard.press("Enter")
    assert page.inner_text("#info1").strip()

def test_T16_month_list_follows_project_length(page):
    for months in (6, 12, 120):
        example(page, project=months, taskm=months)
        assert page.locator("#month option").count() == months + 4

def test_T17_csv_has_no_broken_values(page):
    example(page, doer=1); out = csv(page)
    assert out["result_cash"] == "never"
    assert not {"Infinity", "NaN", "undefined", "null"} & set(out.values())

def test_T18_removed_items_stay_removed(page):
    assert page.locator("#cur, #fx, #fails, #change, #busy, #b_avoid").count() == 0

@pytest.mark.parametrize("width", [1366, 768, 375], ids=lambda w: f"T19-{w}px")
def test_layout(page, width):
    page.set_viewport_size({"width": width, "height": 900})
    for months in (6, 12, 120):
        example(page, project=months, taskm=months)
        assert page.evaluate("document.documentElement.scrollWidth - innerWidth") <= 0
        cut = page.evaluate("""() => [...document.querySelectorAll('#charts svg text')].filter(t => {
            const a = t.getBoundingClientRect(), b = t.closest('svg').getBoundingClientRect();
            return a.left < b.left - 1 || a.right > b.right + 1 }).map(t => t.textContent)""")
        assert not cut, cut
    example(page, doer=20)
    gap = page.evaluate("""() => { const a = document.querySelector('.mark i').getBoundingClientRect(),
        g = [...document.querySelectorAll('.bar i')].pop().getBoundingClientRect(); return a.left + a.width / 2 - g.left }""")
    assert abs(gap) <= 2

"""The interactive map, built with Textual."""

from functools import lru_cache

from rich.text import Text
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Center, Horizontal, VerticalScroll
from textual.events import Resize
from textual.widgets import Button, Digits, Footer, Static

from .atlas import PRIMES, ROADS, UNEXPLORED


@lru_cache(maxsize=None)
def travel(index: int, p: int) -> tuple[int, list[str]]:
    return ROADS[index].travel(p)


class Junction(Static):
    """Draws the three roads meeting; the chosen one is bright."""

    chosen = 0

    def render(self) -> Text:
        width = self.size.width
        stops = [width * k // 6 for k in (1, 3, 5)]
        middle = stops[1]
        rows = [[" "] * width for _ in range(3)]
        for x in stops:
            rows[0][x] = "│"
        for x in range(stops[0], stops[2] + 1):
            rows[1][x] = "─"
        rows[1][stops[0]], rows[1][middle], rows[1][stops[2]] = "╰", "┼", "╯"
        rows[2][middle] = "▼"
        lit = stops[self.chosen]
        text = Text(no_wrap=True)
        for y, row in enumerate(rows):
            for x, char in enumerate(row):
                on = (
                    (y == 0 and x == lit)
                    or (y == 1 and min(lit, middle) <= x <= max(lit, middle))
                    or y == 2
                )
                text.append(char, "bold #f2b84b" if on else "#4a5578")
            text.append("\n")
        return text


class LanglandsMap(App):
    TITLE = "The Langlands Map"
    CSS = """
    Screen { background: #10142a; color: #dfe4f5; }
    #title { text-align: center; text-style: bold; color: #f2b84b; margin-top: 1; }
    #tagline { text-align: center; color: #98a2c6; }
    #primes { height: 3; align-horizontal: center; margin-top: 1; }
    #primes Label, #primes Static { width: auto; padding: 1 1; }
    .prime { min-width: 7; margin: 0 1; background: #1c2342; color: #dfe4f5; }
    .prime.chosen { background: #f2b84b; color: #10142a; text-style: bold; }
    #roads { height: 7; margin-top: 1; }
    .road { width: 1fr; height: 7; margin: 0 1; background: #1c2342;
            color: #dfe4f5; border: round #4a5578; }
    .road:hover { background: #27305a; }
    .road.chosen { border: round #f2b84b; background: #27305a; }
    Junction { height: 3; }
    #answer { width: auto; color: #f2b84b; }
    #agree { text-align: center; color: #8fd6a8; }
    #detail { height: 1fr; min-height: 6; margin: 1 1 0 1; padding: 0 2;
              border: round #4a5578; border-title-color: #f2b84b; }
    #unexplored { text-align: center; color: #98a2c6; }
    /* Small terminals, down to 80 x 24 */
    .compact #title, .compact #primes, .compact #roads { margin-top: 0; }
    .compact #tagline, .compact #unexplored { display: none; }
    .compact #primes { height: 1; }
    .compact #primes Static { padding: 0 1; }
    .compact .prime { height: 1; border: none; }
    .compact #detail { margin-top: 0; }
    """
    # Priority, because the screen would otherwise use the arrows for scrolling.
    BINDINGS = [
        Binding("left", "road(-1)", "Road", priority=True),
        Binding("right", "road(1)", "Road", priority=True),
        Binding("down", "prime(-1)", "Prime", priority=True),
        Binding("up", "prime(1)", "Prime", priority=True),
        Binding("pagedown", "read(1)", "Read on", priority=True),
        Binding("pageup", "read(-1)", "Back", priority=True),
        Binding("q", "quit", "Quit"),
    ]

    def __init__(self, prime: int = 7) -> None:
        super().__init__()
        self.prime = prime
        self.chosen_road = 0

    def compose(self) -> ComposeResult:
        yield Static("T H E   L A N G L A N D S   M A P", id="title")
        yield Static("One answer, many roads", id="tagline")
        with Horizontal(id="primes"):
            yield Static("Choose a prime:")
            for p in PRIMES:
                yield Button(str(p), id=f"prime-{p}", classes="prime")
        with Horizontal(id="roads"):
            for road in ROADS:
                yield Button(
                    Text(f"{road.branch.upper()}\n\n{road.action}", justify="center"),
                    id=f"road-{road.key}",
                    classes="road",
                )
        yield Junction()
        with Center():
            yield Digits("", id="answer")
        yield Static(id="agree")
        with VerticalScroll(id="detail"):
            yield Static(id="working")
        yield Static("Not yet explored:  " + "  ·  ".join(UNEXPLORED), id="unexplored")
        yield Footer()

    def on_mount(self) -> None:
        self.refresh_map()

    def on_resize(self, event: Resize) -> None:
        self.screen.set_class(event.size.height < 34, "compact")

    def refresh_map(self) -> None:
        p = self.prime
        values = [travel(i, p)[0] for i in range(len(ROADS))]
        for q in PRIMES:
            self.query_one(f"#prime-{q}").set_class(q == p, "chosen")
        for i, road in enumerate(ROADS):
            self.query_one(f"#road-{road.key}").set_class(i == self.chosen_road, "chosen")
        junction = self.query_one(Junction)
        junction.chosen = self.chosen_road
        junction.refresh()

        value, steps = travel(self.chosen_road, p)
        self.query_one("#answer", Digits).update(str(value))
        self.query_one("#agree", Static).update(
            f"✓ All {len(ROADS)} roads give the same answer for p = {p}"
            if len(set(values)) == 1
            else f"✗ The roads disagree: {values}"
        )
        road = ROADS[self.chosen_road]
        text = Text()
        for step in steps:
            text.append(step + "\n")
        text.append("\nWhat can you see from here?  ", "bold #f2b84b")
        text.append(road.view + "\n")
        text.append("Evidence  ", "bold #f2b84b")
        text.append(road.evidence)
        self.query_one("#working", Static).update(text)
        panel = self.query_one("#detail")
        panel.border_title = f"The {road.branch.lower()} road, p = {p}"

    def on_button_pressed(self, event: Button.Pressed) -> None:
        kind, _, name = (event.button.id or "").partition("-")
        if kind == "prime":
            self.prime = int(name)
        else:
            self.chosen_road = [r.key for r in ROADS].index(name)
        self.refresh_map()

    def action_road(self, step: int) -> None:
        self.chosen_road = (self.chosen_road + step) % len(ROADS)
        self.refresh_map()

    def action_prime(self, step: int) -> None:
        i = PRIMES.index(self.prime) + step
        self.prime = PRIMES[max(0, min(i, len(PRIMES) - 1))]
        self.refresh_map()

    def action_read(self, step: int) -> None:
        panel = self.query_one("#detail")
        if step > 0:
            panel.scroll_page_down()
        else:
            panel.scroll_page_up()

import unittest

try:
    from thelanglandsmap.app import LanglandsMap
except ImportError:
    LanglandsMap = None


@unittest.skipIf(LanglandsMap is None, "Textual is not installed")
class AppTests(unittest.IsolatedAsyncioTestCase):
    async def test_clicks_and_keys_move_around_the_map(self):
        from textual.widgets import Digits

        app = LanglandsMap()
        async with app.run_test(size=(110, 42)) as pilot:
            self.assertEqual(app.query_one("#answer", Digits).value, "-2")
            await pilot.click("#road-graphs")
            self.assertEqual(app.chosen_road, 2)
            await pilot.click("#prime-13")
            self.assertEqual(app.query_one("#answer", Digits).value, "4")
            await pilot.press("left")
            self.assertEqual(app.chosen_road, 1)
            await pilot.press("down")
            self.assertEqual(app.prime, 7)

    async def test_explanation_is_visible_in_a_standard_terminal(self):
        app = LanglandsMap()
        async with app.run_test(size=(80, 24)) as pilot:
            await pilot.pause()
            detail = app.query_one("#detail").region
            self.assertGreaterEqual(detail.height, 6)
            self.assertLessEqual(detail.bottom, 24)

    async def test_keys_work_while_the_explanation_has_focus(self):
        app = LanglandsMap()
        async with app.run_test(size=(80, 24)) as pilot:
            detail = app.query_one("#detail")
            detail.focus()
            await pilot.press("pagedown")
            await pilot.pause(0.5)
            self.assertGreater(detail.scroll_y, 0)
            await pilot.press("up", "right")
            self.assertEqual((app.prime, app.chosen_road), (13, 1))

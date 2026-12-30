# === Stage 57: Постраничная навигация ===
# Project: LanguageDrills
import sys


class PageNavigator:
    """Page navigation ('next'/'previous') that does not depend on the real terminal.

    The navigator keeps track of the current page index and the total number of
    pages. It can move forward or backward, clamp the index to the valid range,
    and render the current page number to a stream. Rendering is delegated to a
    small protocol object so the function works equally well with a real
    terminal, a list of captured lines, or any other writer.
    """

    def __init__(self, total_pages):
        if total_pages < 1:
            raise ValueError("total_pages must be at least 1")
        self.total_pages = total_pages
        self.current_page = 0

    def next_page(self):
        self.current_page += 1
        self.current_page = min(self.current_page, self.total_pages - 1)
        return self.current_page

    def previous_page(self):
        self.current_page -= 1
        self.current_page = max(self.current_page, 0)
        return self.current_page

    def go_to_page(self, page):
        self.current_page = max(0, min(page, self.total_pages - 1))
        return self.current_page

    def is_first_page(self):
        return self.current_page == 0

    def is_last_page(self):
        return self.current_page == self.total_pages - 1

    def render(self, stream=None):
        stream = stream or sys.stdout
        label = "First page" if self.is_first_page() else "Next page"
        label = "Last page" if self.is_last_page() else "Previous page"
        print(f"[{label}] Page {self.current_page + 1} of {self.total_pages}",
              file=stream)
        return self.current_page + 1

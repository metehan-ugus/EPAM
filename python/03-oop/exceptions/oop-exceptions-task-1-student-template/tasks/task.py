class Pagination:
    def __init__(self, data, items_on_page):
        # Doğrulamalar
        if not isinstance(items_on_page, int) or items_on_page <= 0:
            raise ValueError("items_on_page must be a positive integer")
        if not isinstance(data, str):
            raise ValueError("data must be a string")
        self._data = data
        self._ipp = items_on_page

    @property
    def page_count(self):
        n = len(self._data)
        if n == 0:
            return 0
        return (n + self._ipp - 1) // self._ipp

    @property
    def item_count(self):
        return len(self._data)

    def count_items_on_page(self, page_number):
        return len(self.display_page(page_number))

    def find_page(self, data):
        if not isinstance(data, str) or data == "":
            raise Exception(f"'{data}' is missing on the pages")

        text = self._data
        ipp = self._ipp
        indices = set()

        start = 0
        while True:
            pos = text.find(data, start)
            if pos == -1:
                break
            end = pos + len(data) - 1
            start_page = pos // ipp
            end_page = end // ipp
            for p in range(start_page, end_page + 1):
                indices.add(p)
            start = pos + 1 

        if not indices:
            raise Exception(f"'{data}' is missing on the pages")

        return sorted(indices)

    def display_page(self, page_number):
        if not isinstance(page_number, int) or page_number < 0 or page_number >= self.page_count:
            raise Exception("Invalid index. Page is missing")

        start = page_number * self._ipp
        end = min(start + self._ipp, len(self._data))
        return self._data[start:end]
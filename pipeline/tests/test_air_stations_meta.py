import sys
import unittest
from pathlib import Path
from unittest import mock

import requests

sys.path[:0] = [str(Path(__file__).resolve().parents[1])]
import air_stations  # noqa: E402


class MetaFallback(unittest.TestCase):
    def test_a_403_from_discomap_falls_back_to_the_blob_copy(self):
        asked = []

        def get(url, **kw):
            asked.append(url)
            if url == air_stations.META_URL:
                raise requests.HTTPError("403 Client Error: Forbidden")
            return mock.Mock(content=b"table")

        with mock.patch.object(air_stations, "get", get):
            self.assertEqual(air_stations.fetch_meta(), b"table")
        self.assertEqual(asked, list(air_stations.META_URLS))

    def test_all_sources_down_raises(self):
        with mock.patch.object(air_stations, "get", side_effect=requests.HTTPError("403")):
            with self.assertRaises(requests.HTTPError):
                air_stations.fetch_meta()


if __name__ == "__main__":
    unittest.main()
